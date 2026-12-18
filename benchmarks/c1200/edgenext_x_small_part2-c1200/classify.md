# EdgeNeXt · `edgenext_x_small_part2-c1200`

Image classification · NX-5 (C1200) · BSTNNX `8.3.1-de1720ad` · model `edgenext_x_small` · part 2 of 2 (`part2`)

Parts in execution order: [`edgenext_x_small_part1-c1200`](../../../benchmarks/c1200/edgenext_x_small_part1-c1200/classify.md) → **`edgenext_x_small_part2-c1200`**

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
| Latency (median) | **8.353 ms** (rounds: 8.354, 8.353, 8.350 ms, 50 inferences per round) |
| Equivalent rate | **119.72 FPS** |
| Probe latency | 8.390 ms |
| NPU memory | 23.4 MiB (weights 6.6 MiB, internal 16.8 MiB, I/O 0.0 MiB) |
| Stability | 599 inferences in 5.00 s, 0 failures |
| `edgenext_x_small` (each package once) | **28.541 ms / 35.04 FPS** |
| Model UID | `0xaed2c28a` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

### Previously reported accuracy

| Metric | Value |
|---|---|
| Accuracy (whole model, INT8) | Top-1 / Top-5 (%) 64.0 / 90.0 on ImageNet-1k val (100 images) |
| FP32 reference (ONNX Runtime, same images) | Top-1 / Top-5 (%) 74.0 / 91.0 |

## Inputs and outputs

| Tensor | Shape | Type | Format | Layout |
|-|-|-|-|-|
| input `/net/stages/stages.2/blocks/blocks.4/Add_output_0` | 1x100x16x16 | INT8 | DEFAULT | DWH |
| outputs | 1 tensor | | | |

## Package

Directory `model/c1200/edgenext_x_small_part2-c1200/`, compiled from [`conversion/configs/c1200/edgenext_x_small_part2-c1200/classify.yaml`](../../../conversion/configs/c1200/edgenext_x_small_part2-c1200/classify.yaml).

| File | Size (bytes) | SHA256 |
|-|-:|-|
| `edgenext_x_small_part2.ModelGraph.bin` | 1,364 | `54d3f7b8b9ee931a0c02c98492b97069f01e9695464851673bfa3e9c2cbcbd19` |
| `edgenext_x_small_part2.ModelGraph.bin.txt` | 24,135 | `a792350c244516fc21f3c195125cce6e577755e3e03705a2cf5ee5792b781403` |
| `edgenext_x_small_part2.meta` | 1,658 | `e740e17e750218393ca9f41a822b983944295f41cf1595cdab75c86e9293d125` |
| `edgenext_x_small_part2.sdag.bin` | 183,296 | `f32ba70e42ed7a7b952c98f734b8abfbddc72067f93a89517c4e70a31f24d135` |
| `weights.bin` | 6,904,640 | `d98736e37f8cd7759c74817d7bd71a5d271b1db76ad2730358497204b93e39f7` |

## Reproduce

On the board, from the repository root:

```bash
sh tools/verify.sh --chip c1200 edgenext_x_small
sh tools/benchmark.sh edgenext_x_small --chip c1200
```
