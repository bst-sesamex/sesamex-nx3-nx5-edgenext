import argparse, copy, json
from pathlib import Path
import numpy as np
import onnxruntime as ort
import timm
from timm.models import edgenext
import torch
import torch.nn as nn
import torch.nn.functional as F
from safetensors.torch import load_file

def cat2(tensors, dim=1):
    while len(tensors) > 1:
        nxt = []
        for i in range(0, len(tensors), 2):
            nxt.append(torch.cat([tensors[i], tensors[i + 1]], dim=dim) if i + 1 < len(tensors) else tensors[i])
        tensors = nxt
    return tensors[0]

class XCA4D(nn.Module):
    def __init__(self, orig: edgenext.CrossCovarianceAttn):
        super().__init__()
        self.num_heads = orig.num_heads
        self.temperature = orig.temperature
        self.qkv = orig.qkv
        self.attn_drop = orig.attn_drop
        self.proj = orig.proj
        self.proj_drop = orig.proj_drop

    def forward(self, x):
        B, N, C = x.shape
        head_dim = C // self.num_heads
        q, k, v = torch.split(self.qkv(x), C, dim=-1)
        q = q.reshape(B, N, self.num_heads, head_dim).permute(0, 2, 3, 1)
        k = k.reshape(B, N, self.num_heads, head_dim).permute(0, 2, 3, 1)
        v = v.reshape(B, N, self.num_heads, head_dim).permute(0, 2, 3, 1)
        attn = (F.normalize(q, dim=3) @ F.normalize(k, dim=3).transpose(-2, -1)) * self.temperature
        attn = attn.softmax(dim=-1)
        attn = self.attn_drop(attn)
        x = (attn @ v).permute(0, 3, 1, 2).reshape(B, N, C)
        return self.proj_drop(self.proj(x))

class FixedPosEmb(nn.Module):
    def __init__(self, emb: torch.Tensor):
        super().__init__()
        self.register_buffer("emb", emb.detach().clone())

    def forward(self, x):
        return self.emb

class Conv4x4Stride4Exact(nn.Module):
    def __init__(self, orig: nn.Conv2d):
        super().__init__()
        out_c, in_c, kh, kw = orig.weight.shape
        assert (kh, kw) == (4, 4) and orig.stride == (4, 4) and orig.padding == (0, 0) and orig.groups == 1
        w = orig.weight.detach()
        w_packed = torch.cat([w[:, :, 0::2, 0::2], w[:, :, 0::2, 1::2], w[:, :, 1::2, 0::2], w[:, :, 1::2, 1::2]], dim=1)
        self.conv = nn.Conv2d(4 * in_c, out_c, kernel_size=2, stride=2, padding=0, bias=(orig.bias is not None))
        with torch.no_grad():
            self.conv.weight.copy_(w_packed)
            if orig.bias is not None:
                self.conv.bias.copy_(orig.bias.detach())

    def forward(self, x):
        x_pack = cat2([x[:, :, 0::2, 0::2], x[:, :, 0::2, 1::2], x[:, :, 1::2, 0::2], x[:, :, 1::2, 1::2]], dim=1)
        return self.conv(x_pack)

class Conv9x9To3x3Exact(nn.Module):
    def __init__(self, orig: nn.Conv2d):
        super().__init__()
        out_c, _, kh, kw = orig.weight.shape
        assert (kh, kw) == (9, 9) and orig.stride == (1, 1) and orig.padding == (4, 4)
        self.branches = nn.ModuleList()
        w = orig.weight.detach()
        for idx, (iy, ix) in enumerate((y, x) for y in range(3) for x in range(3)):
            br = nn.Conv2d(orig.in_channels, out_c, kernel_size=3, stride=1, padding=0, groups=orig.groups,
                           bias=(idx == 0 and orig.bias is not None))
            with torch.no_grad():
                br.weight.copy_(w[:, :, iy*3:(iy+1)*3, ix*3:(ix+1)*3])
                if idx == 0 and orig.bias is not None:
                    br.bias.copy_(orig.bias.detach())
            self.branches.append(br)

    def forward(self, x):
        B, C, H, W = x.shape
        zh = torch.zeros((B, C, 4, W), dtype=x.dtype, device=x.device)
        x = cat2([zh, x, zh], dim=2)
        zw = torch.zeros((B, C, H + 8, 4), dtype=x.dtype, device=x.device)
        x = cat2([zw, x, zw], dim=3)
        acc = None
        for idx, br in enumerate(self.branches):
            iy, ix = divmod(idx, 3)
            sy, sx = iy * 3, ix * 3
            out = br(x[:, :, sy:sy + H + 2, sx:sx + W + 2])
            acc = out if acc is None else (acc + out)
        return acc

def patch_module(mod: nn.Module, pos_cache: dict, prefix=""):
    for name, child in list(mod.named_children()):
        full = f"{prefix}.{name}" if prefix else name
        if isinstance(child, edgenext.CrossCovarianceAttn):
            setattr(mod, name, XCA4D(child))
        elif isinstance(child, edgenext.PositionalEncodingFourier):
            setattr(mod, name, FixedPosEmb(pos_cache[full]))
        elif isinstance(child, nn.Conv2d) and child.kernel_size == (4, 4) and child.stride == (4, 4):
            setattr(mod, name, Conv4x4Stride4Exact(child))
        elif isinstance(child, nn.Conv2d) and child.kernel_size == (9, 9) and child.stride == (1, 1):
            setattr(mod, name, Conv9x9To3x3Exact(child))
        else:
            patch_module(child, pos_cache, full)

class WrappedInputNorm(nn.Module):
    def __init__(self, net):
        super().__init__()
        self.net = net
        mean = torch.tensor([0.485, 0.456, 0.406]).view(1, 3, 1, 1)
        std = torch.tensor([0.229, 0.224, 0.225]).view(1, 3, 1, 1)
        self.register_buffer("mul", (256.0 / 255.0) / std)
        self.register_buffer("sub", mean / std)

    def forward(self, x):
        return self.net(x * self.mul - self.sub)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--variant", required=True)
    ap.add_argument("--weights-dir", required=True)
    ap.add_argument("--out", required=True)
    args = ap.parse_args()

    wdir = Path(args.weights_dir)
    cfg = json.loads((wdir / "config.json").read_text())
    ori = timm.create_model(cfg["architecture"], pretrained=False)
    ori.load_state_dict(load_file(str(wdir / "model.safetensors")), strict=True)
    ori.eval()

    x_raw = torch.rand(1, 3, 256, 256)
    pos_cache = {}
    hooks = []
    for mname, mod in ori.named_modules():
        if isinstance(mod, edgenext.PositionalEncodingFourier):
            def _make_hook(k):
                def _hk(_m, _inp, out):
                    pos_cache[k] = out.detach()
                return _hk
            hooks.append(mod.register_forward_hook(_make_hook(mname)))
    with torch.no_grad():
        y_ori = WrappedInputNorm(ori)(x_raw)
    for h in hooks:
        h.remove()

    patched = copy.deepcopy(ori)
    patch_module(patched, pos_cache)
    patched.eval()
    wrapped = WrappedInputNorm(patched).eval()
    with torch.no_grad():
        y_pat = wrapped(x_raw)
    diff_pt = float((y_ori - y_pat).abs().max())

    Path(args.out).parent.mkdir(parents=True, exist_ok=True)
    torch.onnx.export(wrapped, x_raw, args.out, input_names=["images"], output_names=["logits"], opset_version=17, dynamo=False)
    sess = ort.InferenceSession(args.out, providers=["CPUExecutionProvider"])
    y_ort = sess.run(["logits"], {"images": x_raw.numpy()})[0]
    diff_ort = float(np.abs(y_ori.numpy() - y_ort).max())
    print(f"[{args.variant}] PT max_diff={diff_pt:.2e}, ORT max_diff={diff_ort:.2e} -> {args.out}")

if __name__ == "__main__":
    main()
