# EdgeNeXt · `edgenext_base_part2-c1200`

Image classification · NX-5 (C1200) · BSTNNX `8.3.1-de1720ad` · model `edgenext_base` · part 2 of 2 (`part2`)

Parts in execution order: [`edgenext_base_part1-c1200`](../../../benchmarks/c1200/edgenext_base_part1-c1200/classify.md) → **`edgenext_base_part2-c1200`**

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
| Latency (median) | **17.175 ms** (rounds: 17.175, 17.205, 17.163 ms, 20 inferences per round) |
| Equivalent rate | **58.22 FPS** |
| Probe latency | 17.114 ms |
| NPU memory | 73.1 MiB (weights 36.4 MiB, internal 36.6 MiB, I/O 0.1 MiB) |
| Stability | 291 inferences in 5.00 s, 0 failures |
| `edgenext_base` (each package once) | **51.172 ms / 19.54 FPS** |
| Model UID | `0xfd6191ab` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

### Previously reported accuracy

| Metric | Value |
|---|---|
| Accuracy (whole model, INT8) | Top-1 / Top-5 (%) 70.0 / 94.0 on ImageNet-1k val (100 images) |
| FP32 reference (ONNX Runtime, same images) | Top-1 / Top-5 (%) 79.0 / 96.0 |

## Inputs and outputs

| Tensor | Shape | Type | Format | Layout |
|-|-|-|-|-|
| input `/net/stages/stages.2/blocks/blocks.4/Add_output_0` | 1x288x16x16 | INT8 | DEFAULT | DWH |
| outputs | 1 tensor | | | |

## Package

Directory `model/c1200/edgenext_base_part2-c1200/`, compiled from [`conversion/configs/c1200/edgenext_base_part2-c1200/classify.yaml`](../../../conversion/configs/c1200/edgenext_base_part2-c1200/classify.yaml).

| File | Size (bytes) | SHA256 |
|-|-:|-|
| `edgenext_base_part2.ModelGraph.bin` | 1,364 | `ef2164214414b90ef8d57b59198e0fe4bc2af9ff9d667bcf4dc0960686923fac` |
| `edgenext_base_part2.ModelGraph.bin.txt` | 24,133 | `89201d8007ca4e19383f2747944498b3935ebcd255405019f5e58e3cb703c115` |
| `edgenext_base_part2.meta` | 1,654 | `14986b9fc0c0b066050641dfc0ddc2d140c0a8ea83da85460bf54f452113d643` |
| `edgenext_base_part2.sdag.bin` | 195,072 | `70c436cc716522601b0b8d6c049bfbd4f16c07a045eeed4693371f882a0d29b9` |
| `weights.bin` | 38,194,496 | `37e2e7179c44115865e6b04e1316100b984d2e598bbaf3a8a8bcead13195c4c2` |

## Reproduce

On the board, from the repository root:

```bash
sh tools/verify.sh --chip c1200 edgenext_base
sh tools/benchmark.sh edgenext_base --chip c1200
```
