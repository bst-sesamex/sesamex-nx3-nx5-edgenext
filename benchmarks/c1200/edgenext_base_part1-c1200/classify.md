# EdgeNeXt · `edgenext_base_part1-c1200`

Image classification · NX-5 (C1200) · BSTNNX `8.3.1-de1720ad` · model `edgenext_base` · part 1 of 2 (`part1`)

Parts in execution order: **`edgenext_base_part1-c1200`** → [`edgenext_base_part2-c1200`](../../../benchmarks/c1200/edgenext_base_part2-c1200/classify.md)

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
| Latency (median) | **33.997 ms** (rounds: 33.997, 34.032, 33.967 ms, 20 inferences per round) |
| Equivalent rate | **29.41 FPS** |
| Probe latency | 33.936 ms |
| NPU memory | 144.6 MiB (weights 41.4 MiB, internal 102.8 MiB, I/O 0.3 MiB) |
| Stability | 147 inferences in 5.00 s, 0 failures |
| `edgenext_base` (each package once) | **51.172 ms / 19.54 FPS** |
| Model UID | `0xc97f0d41` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

### Previously reported accuracy

| Metric | Value |
|---|---|
| Accuracy (whole model, INT8) | Top-1 / Top-5 (%) 70.0 / 94.0 on ImageNet-1k val (100 images) |
| FP32 reference (ONNX Runtime, same images) | Top-1 / Top-5 (%) 79.0 / 96.0 |

## Inputs and outputs

| Tensor | Shape | Type | Format | Layout |
|-|-|-|-|-|
| input `images` | 1x3x256x256 | UINT8 | RGB888P | WHD |
| outputs | 1 tensor | | | |

## Package

Directory `model/c1200/edgenext_base_part1-c1200/`, compiled from [`conversion/configs/c1200/edgenext_base_part1-c1200/classify.yaml`](../../../conversion/configs/c1200/edgenext_base_part1-c1200/classify.yaml).

| File | Size (bytes) | SHA256 |
|-|-:|-|
| `edgenext_base_part1.ModelGraph.bin` | 920 | `ff949a7e52cad5813d8440eccb93dc46fbd4a1d32d0f6910c50a8b9521b51e6c` |
| `edgenext_base_part1.ModelGraph.bin.txt` | 16,123 | `c6bb6ebe49121c19359387a54cb019a992da57391ad8e8e8e6f8e96bd3a8ab46` |
| `edgenext_base_part1.meta` | 1,616 | `bcd4cc2c95f467be4ae726e666c5c6dc825f08e8ba94090b2cbd648d85bfe7fa` |
| `edgenext_base_part1.sdag.bin` | 273,920 | `3fbf897b518b15afaae6773916dde042f36aa8433666b63c473d39dc6a3a2e6a` |
| `weights.bin` | 43,418,624 | `1320732236aeb5e44c8abae6fb6c6f607e664fe547c5593ace91bc37fc13e04a` |

## Reproduce

On the board, from the repository root:

```bash
sh tools/verify.sh --chip c1200 edgenext_base
sh tools/benchmark.sh edgenext_base --chip c1200
```
