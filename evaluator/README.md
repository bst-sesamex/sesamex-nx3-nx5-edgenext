English | [简体中文](./README_cn.md)

# EdgeNeXt evaluation

This document describes how the performance and accuracy figures of this repository are produced.

## Prerequisites

- Board: NX-3000-D008-M or NX-5000-D016-M with libbsnnrt 0.13.0 and PyBSNN.
- Model packages under `model/<chip>/` checked with `sh tools/verify.sh --chip <chip>`.
- For accuracy: Python 3 with numpy and opencv-python on the board; onnxruntime (FP32 reference) on a host PC.

## NPU inference benchmark

2026-12-18 · libbsnnrt 0.13.0 · firmware master-v8.0.0 · automatic engine selection.

| Board | System | Kernel | bstnpu driver |
|---|---|---|---|
| NX-3000-D008-M | 2.1.0_20261117-001338_371859 | 5.10.59+2.0.0-rt52 | 0.1.5 |
| NX-5000-D016-M | V2.1.1_20261210-224245_391612 | 6.1.64-rt17 | 0.2.3 |

Each package runs with random inputs and batch size 1. After one warm-up, a monotonic clock on the board measures only `bsnn_run` and `bsnn_wait`. Input copies, explicit memory synchronization and CPU pre- and post-processing are excluded. Each of three rounds averages N calls. The reported latency is the median of the three round means. Equivalent FPS is 1000 divided by latency in milliseconds. For split models, each package contributes its independently measured latency once. This sum excludes inter-stage processing and repeated calls. It does not measure full task throughput.

An independent two-call probe sets N to 50 below 15 ms, 20 from 15 to under 80 ms, 8 from 80 to under 300 ms, or 3 at 300 ms and above. Single-package rates use unrounded latency. Split estimates add the reported millisecond values. A separate stability test runs for at least five seconds and counts calls by completion status. Numbered links lead to the reports. Timing does not verify accuracy.

| Model | Packages | NX-3000-D008-M (ms / FPS) | NX-5000-D016-M (ms / FPS) |
|---|---:|---:|---:|
| `edgenext_base` | 2 | 74.180 / 13.48 ([1](../benchmarks/a1000/edgenext_base_part1-a1000/classify.md) [2](../benchmarks/a1000/edgenext_base_part2-a1000/classify.md)) | 51.172 / 19.54 ([1](../benchmarks/c1200/edgenext_base_part1-c1200/classify.md) [2](../benchmarks/c1200/edgenext_base_part2-c1200/classify.md)) |
| `edgenext_small` | 2 | 47.661 / 20.98 ([1](../benchmarks/a1000/edgenext_small_part1-a1000/classify.md) [2](../benchmarks/a1000/edgenext_small_part2-a1000/classify.md)) | 33.144 / 30.17 ([1](../benchmarks/c1200/edgenext_small_part1-c1200/classify.md) [2](../benchmarks/c1200/edgenext_small_part2-c1200/classify.md)) |
| `edgenext_x_small` | 2 | 42.088 / 23.76 ([1](../benchmarks/a1000/edgenext_x_small_part1-a1000/classify.md) [2](../benchmarks/a1000/edgenext_x_small_part2-a1000/classify.md)) | 28.541 / 35.04 ([1](../benchmarks/c1200/edgenext_x_small_part1-c1200/classify.md) [2](../benchmarks/c1200/edgenext_x_small_part2-c1200/classify.md)) |
| `edgenext_xx_small` | 1 | 33.996 / 29.42 ([1](../benchmarks/a1000/edgenext_xx_small-a1000/classify.md)) | 22.445 / 44.55 ([1](../benchmarks/c1200/edgenext_xx_small-c1200/classify.md)) |

### Reproduce on the board

Install g++ with C++17 support and the libbsnnrt and libbsrpc development files on the board. Start Bash at the repository root and select the target platform.

```bash
CHIP=a1000  # NX-3000-D008-M: a1000, NX-5000-D016-M: c1200
sh tools/bench/build.sh
sh tools/verify.sh --chip "$CHIP" edgenext_base
sh tools/benchmark.sh edgenext_base --chip "$CHIP"
```

## Accuracy

| Model | Dataset | Metric | FP32 (ONNX Runtime) | NX-3000-D008-M (INT8) | NX-5000-D016-M (INT8) |
|-|-|-|-:|-:|-:|
| `edgenext_base` | ImageNet-1k val (100 images) | Top-1 / Top-5 (%) | 77.0 / 95.0 | 72.0 / 94.0 | 70.0 / 94.0 |
| `edgenext_small` | ImageNet-1k val (100 images) | Top-1 / Top-5 (%) | 75.0 / 92.0 | 76.0 / 92.0 | 76.0 / 92.0 |
| `edgenext_x_small` | ImageNet-1k val (100 images) | Top-1 / Top-5 (%) | 74.0 / 91.0 | 72.0 / 90.0 | 64.0 / 90.0 |
| `edgenext_xx_small` | ImageNet-1k val (100 images) | Top-1 / Top-5 (%) | 62.0 / 86.0 | 60.0 / 80.0 | 60.0 / 81.0 |

### EdgeNeXt Base accuracy on Kalos

The NX-3000-D008-M and FP32 evaluations on 2026-12-18 used the 100 images listed below. The NX-5000-D016-M values and the FP32 reference in the NX-5000-D016-M package reports come from an earlier evaluation. The FP32 value in the Base row above is from the NX-3000-D008-M evaluation. The timing benchmark uses random inputs. Accuracy is measured separately using labeled images.

1. Resize each image with OpenCV bilinear interpolation, preserving the aspect ratio and setting the short side to 292 pixels. Center-crop to 256 × 256. Feed planar BGR UINT8 to the board. For the FP32 ONNX model, convert to RGB and divide the floating-point pixel values by 256.
2. Run `part1` followed by `part2` on NX-3000-D008-M. Dequantize the first output using a scale of 1/2048, then requantize to INT8 using the second stage input scale of 0.125. If PyBSNN has already dequantized the output, apply only the requantization step.
3. Rank the first 1,000 valid logits from the second stage in descending order, breaking ties by smaller class ID. The correct class ranked first for 72 images and in the top five for 94. The FP32 reference used ONNX Runtime 1.19.2.

The C++ demo uses this resize procedure. The Python demo's `preprocess` function defaults to a short side of 256 pixels. To reproduce the table, resize the short side to 292 pixels before taking the 256 × 256 center crop.

### Datasets

- ImageNet-1k: the 100 validation images listed in [imagenet_val100.txt](./imagenet_val100.txt) (file name and class index). Put them in one directory and keep the synset prefix of the file names.

Datasets are not included in this repository; obtain them from their official sources under their licenses.
