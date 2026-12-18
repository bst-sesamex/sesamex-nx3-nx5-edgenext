# EdgeNeXt · `edgenext_xx_small-c1200`

Image classification · NX-5 (C1200) · BSTNNX `8.3.1-de1720ad` · model `edgenext_xx_small`

## Test environment

| Item | Value |
|---|---|
| Board | Aura · NX-5 (C1200) |
| System | BST OS `V2.1.1_20261210-224245_391612`, kernel `6.1.64-rt17` |
| Runtime | libbsnnrt `0.13.0`, bstnpu `0.2.3`, firmware `master-v8.0.0`, auto engine |
| Tool | `tools/bench/bsnn_bench` (native C++17 build) |
| Method | Random input, batch 1. One untimed warm-up. Each of three rounds averages N synchronous `bsnn_run` + `bsnn_wait` calls. Report the median of the round means. Exclude input copies, explicit memory synchronization, CPU preprocessing and postprocessing. |
| Round length | A separate probe selects 50, 20, 8 or 3 calls per round at thresholds of 15, 80 and 300 ms. |
| Stability | Separate back-to-back run for at least 5 seconds after timing. |
| Date | 2026-12-18 |

## Results

| Item | Value |
|---|---|
| Timing status | Completed |
| Latency (median) | **22.445 ms** (rounds: 22.445, 22.465, 22.435 ms, 20 inferences per round) |
| Equivalent rate | **44.55 FPS** |
| Probe latency | 22.642 ms |
| NPU memory | 67.6 MiB (weights 15.2 MiB, internal 52.2 MiB, I/O 0.2 MiB) |
| Stability | 223 inferences in 5.01 s, 0 failures |
| Model UID | `0x90b4d18f` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

### Previously reported accuracy

| Metric | Value |
|---|---|
| Accuracy (whole model, INT8) | Top-1 / Top-5 (%) 60.0 / 81.0 on ImageNet-1k val (100 images) |
| FP32 reference (ONNX Runtime, same images) | Top-1 / Top-5 (%) 62.0 / 86.0 |

## Inputs and outputs

| Tensor | Shape | Type | Format | Layout |
|-|-|-|-|-|
| input `images` | 1x3x256x256 | UINT8 | RGB888P | WHD |
| outputs | 1 tensor | | | |

## Package

Directory `model/c1200/edgenext_xx_small-c1200/`, compiled from [`conversion/configs/c1200/edgenext_xx_small-c1200/classify.yaml`](../../../conversion/configs/c1200/edgenext_xx_small-c1200/classify.yaml).

| File | Size (bytes) | SHA256 |
|-|-:|-|
| `edgenext_xx_small.ModelGraph.bin` | 1,704 | `901fa0a8ab2d9dbdf1ac86a58ffa44514bfaff24178f14b1be77675f9771705c` |
| `edgenext_xx_small.ModelGraph.bin.txt` | 30,274 | `543ac878e3813685cbf825205d052e5bd2b57ebe78e69b330a6164af70e8d12b` |
| `edgenext_xx_small.meta` | 1,569 | `3271b02a0ec4c690ec022ceaa85e3c55ff59de9cfb6b886f62ee2f94666f8387` |
| `edgenext_xx_small.sdag.bin` | 399,616 | `faf24f3828bd37f671ab1058f3db358afe8b87f922b93dbe520647c0151fcf6a` |
| `weights.bin` | 15,944,576 | `4b71b76d9b9960ccd98d65e47796759b5a65fbc5c205a9dac8c3ef68004b3649` |

## Reproduce

On the board, from the repository root:

```bash
sh tools/verify.sh --chip c1200 edgenext_xx_small
sh tools/benchmark.sh edgenext_xx_small --chip c1200
```
