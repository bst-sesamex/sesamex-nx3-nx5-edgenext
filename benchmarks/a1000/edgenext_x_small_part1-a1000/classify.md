# EdgeNeXt · `edgenext_x_small_part1-a1000`

Image classification · NX-3 (A1000) · BSTNNX `8.3.1-de1720ad` · model `edgenext_x_small` · part 1 of 2 (`part1`)

Parts in execution order: **`edgenext_x_small_part1-a1000`** → [`edgenext_x_small_part2-a1000`](../../../benchmarks/a1000/edgenext_x_small_part2-a1000/classify.md)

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
| Latency (median) | **30.719 ms** (rounds: 30.718, 30.719, 30.720 ms, 20 inferences per round) |
| Equivalent rate | **32.55 FPS** |
| Probe latency | 30.750 ms |
| NPU memory | 50.7 MiB (weights 12.8 MiB, internal 37.6 MiB, I/O 0.2 MiB) |
| Stability | 163 inferences in 5.02 s, 0 failures |
| `edgenext_x_small` (each package once) | **42.088 ms / 23.76 FPS** |
| Model UID | `0x1e9cf52f` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

### Previously reported accuracy

| Metric | Value |
|---|---|
| Accuracy (whole model, INT8) | Top-1 / Top-5 (%) 72.0 / 90.0 on ImageNet-1k val (100 images) |
| FP32 reference (ONNX Runtime, same images) | Top-1 / Top-5 (%) 74.0 / 91.0 |

## Inputs and outputs

| Tensor | Shape | Type | Format | Layout |
|-|-|-|-|-|
| input `images` | 1x3x256x256 | UINT8 | RGB888P | WHD |
| outputs | 1 tensor | | | |

## Package

Directory `model/a1000/edgenext_x_small_part1-a1000/`, compiled from [`conversion/configs/a1000/edgenext_x_small_part1-a1000/classify.yaml`](../../../conversion/configs/a1000/edgenext_x_small_part1-a1000/classify.yaml).

| File | Size (bytes) | SHA256 |
|-|-:|-|
| `edgenext_x_small_part1.ModelGraph.bin` | 920 | `41b4c9e3f21460986593d48b5e6a157004113eec06852e1c128f376e63d1e232` |
| `edgenext_x_small_part1.ModelGraph.bin.txt` | 16,123 | `ba89626f257b679514e41c45b5cf21de23d44048927e3d02cad6489eccbfe652` |
| `edgenext_x_small_part1.meta` | 1,620 | `c76c465c0b91204c81b7400f73fbce76733fd8394ad7e6fe8eed62f69c3846d9` |
| `edgenext_x_small_part1.sdag.bin` | 372,224 | `2e562f762f93b918b879414f1769a83f72e0bad445aac6636d0ecccea3210816` |
| `weights.bin` | 13,452,352 | `3fe49d3c0c9d7f2fedcbfc551378a664fe8cf6d46cf779e9d96a6e21c8810bb9` |

## Reproduce

On the board, from the repository root:

```bash
sh tools/verify.sh --chip a1000 edgenext_x_small
sh tools/benchmark.sh edgenext_x_small --chip a1000
```
