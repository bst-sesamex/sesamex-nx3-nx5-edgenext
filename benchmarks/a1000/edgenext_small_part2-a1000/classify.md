# EdgeNeXt · `edgenext_small_part2-a1000`

Image classification · NX-3 (A1000) · BSTNNX `8.3.1-de1720ad` · model `edgenext_small` · part 2 of 2 (`part2`)

Parts in execution order: [`edgenext_small_part1-a1000`](../../../benchmarks/a1000/edgenext_small_part1-a1000/classify.md) → **`edgenext_small_part2-a1000`**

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
| Latency (median) | **11.810 ms** (rounds: 11.862, 11.810, 11.809 ms, 50 inferences per round) |
| Equivalent rate | **84.67 FPS** |
| Probe latency | 11.942 ms |
| NPU memory | 26.2 MiB (weights 12.5 MiB, internal 13.7 MiB, I/O 0.0 MiB) |
| Stability | 423 inferences in 5.00 s, 0 failures |
| `edgenext_small` (each package once) | **47.661 ms / 20.98 FPS** |
| Model UID | `0x7a80e8d3` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

### Previously reported accuracy

| Metric | Value |
|---|---|
| Accuracy (whole model, INT8) | Top-1 / Top-5 (%) 76.0 / 92.0 on ImageNet-1k val (100 images) |
| FP32 reference (ONNX Runtime, same images) | Top-1 / Top-5 (%) 75.0 / 92.0 |

## Inputs and outputs

| Tensor | Shape | Type | Format | Layout |
|-|-|-|-|-|
| input `/net/stages/stages.2/blocks/blocks.4/Add_output_0` | 1x160x16x16 | INT8 | DEFAULT | DWH |
| outputs | 1 tensor | | | |

## Package

Directory `model/a1000/edgenext_small_part2-a1000/`, compiled from [`conversion/configs/a1000/edgenext_small_part2-a1000/classify.yaml`](../../../conversion/configs/a1000/edgenext_small_part2-a1000/classify.yaml).

| File | Size (bytes) | SHA256 |
|-|-:|-|
| `edgenext_small_part2.ModelGraph.bin` | 1,364 | `fcc4336be0d9c0b55c9855afb4abdbab30e284aa628757d7884404170354995e` |
| `edgenext_small_part2.ModelGraph.bin.txt` | 24,133 | `4e0aceb7e817eee4a659f27c175cf7db08c8b4e9da59a57a764c7fcf5c9fcdb1` |
| `edgenext_small_part2.meta` | 1,658 | `13f6ff5b040a73b378ced83e87f298764aa3df798c261418387fa33c196a5aa2` |
| `edgenext_small_part2.sdag.bin` | 191,488 | `547ade1868f310f4a948fba572c13af70044c0f4e150658e9c67fe66cf2e2003` |
| `weights.bin` | 13,080,960 | `88e49583278e93a9a74e2720c9ea8c581f51dd3d781fe8a641bc3559a3ddb525` |

## Reproduce

On the board, from the repository root:

```bash
sh tools/verify.sh --chip a1000 edgenext_small
sh tools/benchmark.sh edgenext_small --chip a1000
```
