# EdgeNeXt · `edgenext_x_small_part1-c1200`

Image classification · NX-5 (C1200) · BSTNNX `8.3.1-de1720ad` · model `edgenext_x_small` · part 1 of 2 (`part1`)

Parts in execution order: **`edgenext_x_small_part1-c1200`** → [`edgenext_x_small_part2-c1200`](../../../benchmarks/c1200/edgenext_x_small_part2-c1200/classify.md)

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
| Latency (median) | **20.188 ms** (rounds: 20.217, 20.173, 20.188 ms, 20 inferences per round) |
| Equivalent rate | **49.54 FPS** |
| Probe latency | 20.122 ms |
| NPU memory | 63.8 MiB (weights 15.0 MiB, internal 48.5 MiB, I/O 0.2 MiB) |
| Stability | 248 inferences in 5.02 s, 0 failures |
| `edgenext_x_small` (each package once) | **28.541 ms / 35.04 FPS** |
| Model UID | `0x2b7f8ffc` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

### Previously reported accuracy

| Metric | Value |
|---|---|
| Accuracy (whole model, INT8) | Top-1 / Top-5 (%) 64.0 / 90.0 on ImageNet-1k val (100 images) |
| FP32 reference (ONNX Runtime, same images) | Top-1 / Top-5 (%) 74.0 / 91.0 |

## Inputs and outputs

| Tensor | Shape | Type | Format | Layout |
|-|-|-|-|-|
| input `images` | 1x3x256x256 | UINT8 | RGB888P | WHD |
| outputs | 1 tensor | | | |

## Package

Directory `model/c1200/edgenext_x_small_part1-c1200/`, compiled from [`conversion/configs/c1200/edgenext_x_small_part1-c1200/classify.yaml`](../../../conversion/configs/c1200/edgenext_x_small_part1-c1200/classify.yaml).

| File | Size (bytes) | SHA256 |
|-|-:|-|
| `edgenext_x_small_part1.ModelGraph.bin` | 920 | `41b4c9e3f21460986593d48b5e6a157004113eec06852e1c128f376e63d1e232` |
| `edgenext_x_small_part1.ModelGraph.bin.txt` | 16,123 | `ba89626f257b679514e41c45b5cf21de23d44048927e3d02cad6489eccbfe652` |
| `edgenext_x_small_part1.meta` | 1,618 | `25f0fdf1e0de146abc5e5be6825f60682db1b80fe729b009a03b36ec9770716a` |
| `edgenext_x_small_part1.sdag.bin` | 269,568 | `c99ceeef0bfc380cfaa84dd9f761f973332bb959151d3a52860ad3196b871ec2` |
| `weights.bin` | 15,760,000 | `f08770e4c29ab609637cbe91a53ef9d365b5cae5e87ce587c83f7d04f09038a3` |

## Reproduce

On the board, from the repository root:

```bash
sh tools/verify.sh --chip c1200 edgenext_x_small
sh tools/benchmark.sh edgenext_x_small --chip c1200
```
