# EdgeNeXt · `edgenext_small_part1-c1200`

Image classification · NX-5 (C1200) · BSTNNX `8.3.1-de1720ad` · model `edgenext_small` · part 1 of 2 (`part1`)

Parts in execution order: **`edgenext_small_part1-c1200`** → [`edgenext_small_part2-c1200`](../../../benchmarks/c1200/edgenext_small_part2-c1200/classify.md)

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
| Latency (median) | **24.183 ms** (rounds: 24.183, 24.202, 24.180 ms, 20 inferences per round) |
| Equivalent rate | **41.35 FPS** |
| Probe latency | 24.151 ms |
| NPU memory | 86.9 MiB (weights 22.8 MiB, internal 63.8 MiB, I/O 0.3 MiB) |
| Stability | 207 inferences in 5.02 s, 0 failures |
| `edgenext_small` (each package once) | **33.144 ms / 30.17 FPS** |
| Model UID | `0x6fa75518` |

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

Directory `model/c1200/edgenext_small_part1-c1200/`, compiled from [`conversion/configs/c1200/edgenext_small_part1-c1200/classify.yaml`](../../../conversion/configs/c1200/edgenext_small_part1-c1200/classify.yaml).

| File | Size (bytes) | SHA256 |
|-|-:|-|
| `edgenext_small_part1.ModelGraph.bin` | 920 | `ff949a7e52cad5813d8440eccb93dc46fbd4a1d32d0f6910c50a8b9521b51e6c` |
| `edgenext_small_part1.ModelGraph.bin.txt` | 16,123 | `c6bb6ebe49121c19359387a54cb019a992da57391ad8e8e8e6f8e96bd3a8ab46` |
| `edgenext_small_part1.meta` | 1,617 | `fd46b96f00a080389c577c5167339e207d89604bafad70e839889f55be631bd2` |
| `edgenext_small_part1.sdag.bin` | 271,872 | `ec00aaf4433c66b9fab1cd12cef55f44418b987dfecb3e628317a0f6e56b180d` |
| `weights.bin` | 23,942,400 | `d18f2a0a657c69349481d01390909f67ec3093772fcdb3c89599fb582ed27160` |

## Reproduce

On the board, from the repository root:

```bash
sh tools/verify.sh --chip c1200 edgenext_small
sh tools/benchmark.sh edgenext_small --chip c1200
```
