# EdgeNeXt · `edgenext_xx_small-a1000`

Image classification · NX-3 (A1000) · BSTNNX `8.3.1-de1720ad` · model `edgenext_xx_small`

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
| Latency (median) | **33.996 ms** (rounds: 33.999, 33.996, 33.994 ms, 20 inferences per round) |
| Equivalent rate | **29.42 FPS** |
| Probe latency | 34.032 ms |
| NPU memory | 47.3 MiB (weights 12.1 MiB, internal 35.0 MiB, I/O 0.2 MiB) |
| Stability | 147 inferences in 5.01 s, 0 failures |
| Model UID | `0xeadeee72` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

### Previously reported accuracy

| Metric | Value |
|---|---|
| Accuracy (whole model, INT8) | Top-1 / Top-5 (%) 60.0 / 80.0 on ImageNet-1k val (100 images) |
| FP32 reference (ONNX Runtime, same images) | Top-1 / Top-5 (%) 62.0 / 86.0 |

## Inputs and outputs

| Tensor | Shape | Type | Format | Layout |
|-|-|-|-|-|
| input `images` | 1x3x256x256 | UINT8 | RGB888P | WHD |
| outputs | 1 tensor | | | |

## Package

Directory `model/a1000/edgenext_xx_small-a1000/`, compiled from [`conversion/configs/a1000/edgenext_xx_small-a1000/classify.yaml`](../../../conversion/configs/a1000/edgenext_xx_small-a1000/classify.yaml).

| File | Size (bytes) | SHA256 |
|-|-:|-|
| `edgenext_xx_small.ModelGraph.bin` | 1,728 | `104287d145c58a760368df78555445cbf6b210c8506c8b23aa5a5225d3d2fe42` |
| `edgenext_xx_small.ModelGraph.bin.txt` | 30,710 | `aac204d2ea971aca72568e0431633a78595795502e48497dfe91557eefb1c898` |
| `edgenext_xx_small.meta` | 1,571 | `3b63938b2be16f1b363c5aa8dd5bcfc54c511214129b08af6f1509802ee0e4ad` |
| `edgenext_xx_small.sdag.bin` | 505,856 | `20edfe4208426d0ab0575305e9e3968b89cfaad47b08a4475f96059f613cec7c` |
| `weights.bin` | 12,698,944 | `3c9436b9ab81f7e6a2f557b519ef3dcd46a1dad5e745a5c5501250b38b59f492` |

## Reproduce

On the board, from the repository root:

```bash
sh tools/verify.sh --chip a1000 edgenext_xx_small
sh tools/benchmark.sh edgenext_xx_small --chip a1000
```
