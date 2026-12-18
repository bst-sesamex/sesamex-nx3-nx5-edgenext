# EdgeNeXt · `edgenext_small_part1-a1000`

Image classification · NX-3 (A1000) · BSTNNX `8.3.1-de1720ad` · model `edgenext_small` · part 1 of 2 (`part1`)

Parts in execution order: **`edgenext_small_part1-a1000`** → [`edgenext_small_part2-a1000`](../../../benchmarks/a1000/edgenext_small_part2-a1000/classify.md)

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
| Latency (median) | **35.851 ms** (rounds: 35.851, 35.849, 35.884 ms, 20 inferences per round) |
| Equivalent rate | **27.89 FPS** |
| Probe latency | 35.845 ms |
| NPU memory | 69.9 MiB (weights 19.4 MiB, internal 50.2 MiB, I/O 0.3 MiB) |
| Stability | 140 inferences in 5.03 s, 0 failures |
| `edgenext_small` (each package once) | **47.661 ms / 20.98 FPS** |
| Model UID | `0x95abab5e` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

### Previously reported accuracy

| Metric | Value |
|---|---|
| Accuracy (whole model, INT8) | Top-1 / Top-5 (%) 76.0 / 92.0 on ImageNet-1k val (100 images) |
| FP32 reference (ONNX Runtime, same images) | Top-1 / Top-5 (%) 75.0 / 92.0 |

## Inputs and outputs

| Tensor | Shape | Type | Format | Layout |
|-|-|-|-|-|
| input `images` | 1x3x256x256 | UINT8 | RGB888P | WHD |
| outputs | 1 tensor | | | |

## Package

Directory `model/a1000/edgenext_small_part1-a1000/`, compiled from [`conversion/configs/a1000/edgenext_small_part1-a1000/classify.yaml`](../../../conversion/configs/a1000/edgenext_small_part1-a1000/classify.yaml).

| File | Size (bytes) | SHA256 |
|-|-:|-|
| `edgenext_small_part1.ModelGraph.bin` | 928 | `376bbf2bc194795c4e528ea21631a847167ecd03bc45eec248093ee515edb386` |
| `edgenext_small_part1.ModelGraph.bin.txt` | 16,268 | `4707604c05f0c1035391d216b569ee230dcfd94744d81d39bbc3f351f318c416` |
| `edgenext_small_part1.meta` | 1,619 | `eb17da3b6b9cb96795d42c9609ab7c11427c47428f59bbdef4665e8a0208c9c6` |
| `edgenext_small_part1.sdag.bin` | 375,040 | `06fff054a38212b71190c35ccc09d46d2efe26f2dbe2df0a08be39b676a75cbf` |
| `weights.bin` | 20,334,656 | `aa57cf82b2dcd496fa749db523f7644e4f20a1ffaaa68879e65cc9b939404feb` |

## Reproduce

On the board, from the repository root:

```bash
sh tools/verify.sh --chip a1000 edgenext_small
sh tools/benchmark.sh edgenext_small --chip a1000
```
