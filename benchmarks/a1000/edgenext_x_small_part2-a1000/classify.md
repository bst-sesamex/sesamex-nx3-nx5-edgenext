# EdgeNeXt · `edgenext_x_small_part2-a1000`

Image classification · NX-3 (A1000) · BSTNNX `8.3.1-de1720ad` · model `edgenext_x_small` · part 2 of 2 (`part2`)

Parts in execution order: [`edgenext_x_small_part1-a1000`](../../../benchmarks/a1000/edgenext_x_small_part1-a1000/classify.md) → **`edgenext_x_small_part2-a1000`**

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
| Latency (median) | **11.369 ms** (rounds: 11.369, 11.369, 11.364 ms, 50 inferences per round) |
| Equivalent rate | **87.96 FPS** |
| Probe latency | 11.406 ms |
| NPU memory | 18.5 MiB (weights 6.3 MiB, internal 12.2 MiB, I/O 0.0 MiB) |
| Stability | 440 inferences in 5.01 s, 0 failures |
| `edgenext_x_small` (each package once) | **42.088 ms / 23.76 FPS** |
| Model UID | `0xefc179d9` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

### Previously reported accuracy

| Metric | Value |
|---|---|
| Accuracy (whole model, INT8) | Top-1 / Top-5 (%) 72.0 / 90.0 on ImageNet-1k val (100 images) |
| FP32 reference (ONNX Runtime, same images) | Top-1 / Top-5 (%) 74.0 / 91.0 |

## Inputs and outputs

| Tensor | Shape | Type | Format | Layout |
|-|-|-|-|-|
| input `/net/stages/stages.2/blocks/blocks.4/Add_output_0` | 1x100x16x16 | INT8 | DEFAULT | DWH |
| outputs | 1 tensor | | | |

## Package

Directory `model/a1000/edgenext_x_small_part2-a1000/`, compiled from [`conversion/configs/a1000/edgenext_x_small_part2-a1000/classify.yaml`](../../../conversion/configs/a1000/edgenext_x_small_part2-a1000/classify.yaml).

| File | Size (bytes) | SHA256 |
|-|-:|-|
| `edgenext_x_small_part2.ModelGraph.bin` | 1,372 | `eb9afc00ba159599a86dc2cb4537f8c656b60dcd2f665dc52fb6f014cab4c026` |
| `edgenext_x_small_part2.ModelGraph.bin.txt` | 24,281 | `e7155b3f9ba9c9e972323482b52969d22d53024127d3b2f4bb61acd9ca95b0e5` |
| `edgenext_x_small_part2.meta` | 1,659 | `0825d9da592d1b3e8c672b72fae4b1f6d4ee1f955ba0ca070894a28c01d0c152` |
| `edgenext_x_small_part2.sdag.bin` | 184,832 | `8b099ceddd43ad9de538b78015eaa6b5a61c06c4c1d40a636f0af603f13c1595` |
| `weights.bin` | 6,640,064 | `d92eba867e924e98604d4c28b3c95265ac7479270a43d544a6682ac62875bae2` |

## Reproduce

On the board, from the repository root:

```bash
sh tools/verify.sh --chip a1000 edgenext_x_small
sh tools/benchmark.sh edgenext_x_small --chip a1000
```
