# EdgeNeXt · `edgenext_small_part2-c1200`

Image classification · NX-5 (C1200) · BSTNNX `8.3.1-de1720ad` · model `edgenext_small` · part 2 of 2 (`part2`)

Parts in execution order: [`edgenext_small_part1-c1200`](../../../benchmarks/c1200/edgenext_small_part1-c1200/classify.md) → **`edgenext_small_part2-c1200`**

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
| Latency (median) | **8.961 ms** (rounds: 8.961, 8.948, 8.961 ms, 50 inferences per round) |
| Equivalent rate | **111.60 FPS** |
| Probe latency | 9.034 ms |
| NPU memory | 28.3 MiB (weights 12.6 MiB, internal 15.7 MiB, I/O 0.0 MiB) |
| Stability | 558 inferences in 5.00 s, 0 failures |
| `edgenext_small` (each package once) | **33.144 ms / 30.17 FPS** |
| Model UID | `0x21b0bcac` |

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

Directory `model/c1200/edgenext_small_part2-c1200/`, compiled from [`conversion/configs/c1200/edgenext_small_part2-c1200/classify.yaml`](../../../conversion/configs/c1200/edgenext_small_part2-c1200/classify.yaml).

| File | Size (bytes) | SHA256 |
|-|-:|-|
| `edgenext_small_part2.ModelGraph.bin` | 1,348 | `8d08547923705204f897f6ad6fe7db02bd64420218ccb3e9ecb2f5d278360bcd` |
| `edgenext_small_part2.ModelGraph.bin.txt` | 23,843 | `7bcd022976e4711ad2a6dce2e18e06f903a94280013634141b6ae3abceca90f3` |
| `edgenext_small_part2.meta` | 1,655 | `416fc930d4496d6649706aeea890b1fc8ed97c6452d8c3a17132c0be84ac959b` |
| `edgenext_small_part2.sdag.bin` | 187,136 | `0fd8ece6cd6e00bcf72ca2eb771c81b756f087f16a7288c03f15e5ee71c03900` |
| `weights.bin` | 13,211,264 | `790bdddad6eb47f9be2b220103592fc1114292cba03c2cc5d5ecc34bd4d2de36` |

## Reproduce

On the board, from the repository root:

```bash
sh tools/verify.sh --chip c1200 edgenext_small
sh tools/benchmark.sh edgenext_small --chip c1200
```
