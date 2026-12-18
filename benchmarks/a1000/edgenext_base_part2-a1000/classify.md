# EdgeNeXt · `edgenext_base_part2-a1000`

Image classification · NX-3 (A1000) · BSTNNX `8.3.1-de1720ad` · model `edgenext_base` · part 2 of 2 (`part2`)

Parts in execution order: [`edgenext_base_part1-a1000`](../../../benchmarks/a1000/edgenext_base_part1-a1000/classify.md) → **`edgenext_base_part2-a1000`**

## Test environment

| Item | Value |
|---|---|
| Board | Kalos · NX-3 (A1000) |
| System | BST OS `2.1.0_20261117-001338_371859`, kernel `5.10.59+2.0.0-rt52` |
| Runtime | libbsnnrt `0.13.0`, bstnpu `0.1.5`, firmware `master-v8.0.0`, auto engine |
| Tool | `tools/bench/bsnn_bench` (native C++17 build) |
| Method | Random input, batch 1. One untimed warm-up. Each of three rounds averages N synchronous `bsnn_run` + `bsnn_wait` calls. Report the median of the round means. Exclude input copies, explicit memory synchronization, CPU preprocessing and postprocessing. |
| Round length | A separate probe selects 50, 20, 8 or 3 calls per round at thresholds of 15, 80 and 300 ms. |
| Stability | Separate back-to-back run for at least 5 seconds after timing. |
| Date | 2026-12-18 |

## Results

| Item | Value |
|---|---|
| Timing status | Completed |
| Latency (median) | **23.845 ms** (rounds: 23.845, 23.851, 23.839 ms, 20 inferences per round) |
| Equivalent rate | **41.94 FPS** |
| Probe latency | 23.880 ms |
| NPU memory | 61.3 MiB (weights 31.9 MiB, internal 29.3 MiB, I/O 0.1 MiB) |
| Stability | 210 inferences in 5.02 s, 0 failures |
| Deployment status | Supported on Kalos (A1000) as part of the two-stage `edgenext_base` model. |
| `edgenext_base` (each package once) | **74.180 ms / 13.48 FPS** |
| Model UID | `0x3d9643dc` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

### Whole-model accuracy on Kalos

Both stages ran in sequence in a [separate classification evaluation](../../../evaluator/README.md) on 2026-12-18. The test used 100 ImageNet-1k validation images with a 292-pixel short side and a 256 × 256 center crop.

| Metric | Value |
|---|---|
| Accuracy (whole model, INT8) | Top-1 / Top-5 (%) 72.0 / 94.0 |
| FP32 reference (ONNX Runtime, same images) | Top-1 / Top-5 (%) 77.0 / 95.0 |

## Inputs and outputs

| Tensor | Shape | Type | Format | Layout |
|-|-|-|-|-|
| input `/net/stages/stages.2/blocks/blocks.4/Add_output_0` | 1x288x16x16 | INT8 | DEFAULT | DWH |
| outputs | 1 tensor | | | |

## Package

Directory `model/a1000/edgenext_base_part2-a1000/`, compiled from [`conversion/configs/a1000/edgenext_base_part2-a1000/classify.yaml`](../../../conversion/configs/a1000/edgenext_base_part2-a1000/classify.yaml).

| File | Size (bytes) | SHA256 |
|-|-:|-|
| `edgenext_base_part2.ModelGraph.bin` | 1,380 | `26e250f6426fa618cc3f34c3bc3141fe5a763f1d19efe9f48ad141e221dd4b8d` |
| `edgenext_base_part2.ModelGraph.bin.txt` | 24,423 | `4478921cc77634ea90c5a8d6293860fa32cb6f34a91aa1d4abbb9f188e06039d` |
| `edgenext_base_part2.meta` | 1,656 | `410f98ca847b3c9224315acf5e769cee04034f5a20a773e4b4461bbe29d6d949` |
| `edgenext_base_part2.sdag.bin` | 205,312 | `263dcfed3cce4cd2aa8547bc000817f42d27783318f44f38bc4e1732eacab610` |
| `weights.bin` | 33,496,960 | `67791777a1ba9f12fd5d211979facfb38086cc32af9c917324751c1d995930b9` |

## Reproduce

On the board, from the repository root:

```bash
sh tools/verify.sh --chip a1000 edgenext_base
sh tools/benchmark.sh edgenext_base --chip a1000
```
