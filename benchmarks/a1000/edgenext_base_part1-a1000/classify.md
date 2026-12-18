# EdgeNeXt · `edgenext_base_part1-a1000`

Image classification · NX-3 (A1000) · BSTNNX `8.3.1-de1720ad` · model `edgenext_base` · part 1 of 2 (`part1`)

Parts in execution order: **`edgenext_base_part1-a1000`** → [`edgenext_base_part2-a1000`](../../../benchmarks/a1000/edgenext_base_part2-a1000/classify.md)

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
| Latency (median) | **50.335 ms** (rounds: 50.335, 50.329, 50.456 ms, 20 inferences per round) |
| Equivalent rate | **19.87 FPS** |
| Probe latency | 50.349 ms |
| NPU memory | 115.5 MiB (weights 35.3 MiB, internal 79.9 MiB, I/O 0.3 MiB) |
| Stability | 100 inferences in 5.04 s, 0 failures |
| Deployment status | Supported on Kalos (A1000) as part of the two-stage `edgenext_base` model. |
| `edgenext_base` (each package once) | **74.180 ms / 13.48 FPS** |
| Model UID | `0x3233a6a2` |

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
| input `images` | 1x3x256x256 | UINT8 | RGB888P | WHD |
| outputs | 1 tensor | | | |

## Package

Directory `model/a1000/edgenext_base_part1-a1000/`, compiled from [`conversion/configs/a1000/edgenext_base_part1-a1000/classify.yaml`](../../../conversion/configs/a1000/edgenext_base_part1-a1000/classify.yaml).

| File | Size (bytes) | SHA256 |
|-|-:|-|
| `edgenext_base_part1.ModelGraph.bin` | 928 | `376bbf2bc194795c4e528ea21631a847167ecd03bc45eec248093ee515edb386` |
| `edgenext_base_part1.ModelGraph.bin.txt` | 16,268 | `4707604c05f0c1035391d216b569ee230dcfd94744d81d39bbc3f351f318c416` |
| `edgenext_base_part1.meta` | 1,616 | `4ea1ffa6de92fb2a7c4d803c7ce2243724709f852247b89eded129af0ea08bb4` |
| `edgenext_base_part1.sdag.bin` | 377,856 | `a6e27e1c29e48df8df65743a38f314d56dce3c4e891a44ec297107479a78ce33` |
| `weights.bin` | 37,027,008 | `389ac3292e9c095d7fdb28fb8dc581c9dc19ef68322925dcf34cb5209609a5f5` |

## Reproduce

On the board, from the repository root:

```bash
sh tools/verify.sh --chip a1000 edgenext_base
sh tools/benchmark.sh edgenext_base --chip a1000
```
