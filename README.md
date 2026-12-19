English | [简体中文](./README_cn.md)

# EdgeNeXt

Supported platforms: **NX-3000-D008-M** and **NX-5000-D016-M**.

ImageNet-1k image classification with EdgeNeXt (xx_small, x_small, small, base). The models are compiled with BSTNNX 8.3.1 for both platforms. This repository provides the compiled packages, Python and C++ samples, conversion configs and test reports.

## Overview

- **Task**: Image classification
- **Paper**: https://arxiv.org/abs/2206.10589
- **Upstream**: [mmaaz60/EdgeNeXt](https://github.com/mmaaz60/EdgeNeXt), [timm](https://github.com/huggingface/pytorch-image-models)
- **Toolchain**: BSTNNX 8.3.1 (`8.3.1-de1720ad`)
- **Board runtime**: libbsnnrt 0.13.0
Training code is not part of this repository.

### Deployment notes

- The model takes a 256 × 256 planar BGR image (UINT8). The NPU converts BGR to RGB. ImageNet mean and standard deviation normalization is folded into the model.
- The final stage outputs 1,000 INT16 logits. Dequantize them using the package metadata, then compute softmax and Top-K on the CPU.
- `edgenext_x_small`, `edgenext_small` and `edgenext_base` are split at `stages.2/blocks.4` into `part1` and `part2`.

### Upstream pretrained weights

- Official checkpoints via `timm` (`edgenext_xx_small`, `edgenext_x_small`, `edgenext_small`, `edgenext_base`): https://huggingface.co/timm (upstream: https://github.com/mmaaz60/EdgeNeXt/releases)

## Supported models

| Model | Task | Input | Parts | NX-3000-D008-M (FPS) | NX-5000-D016-M (FPS) |
|-|-|-|-:|-:|-:|
| `edgenext_base` | Image classification | 1x3x256x256 | 2 | 13.48 ([1](benchmarks/a1000/edgenext_base_part1-a1000/classify.md) + [2](benchmarks/a1000/edgenext_base_part2-a1000/classify.md)) | 19.54 ([1](benchmarks/c1200/edgenext_base_part1-c1200/classify.md) + [2](benchmarks/c1200/edgenext_base_part2-c1200/classify.md)) |
| `edgenext_small` | Image classification | 1x3x256x256 | 2 | 20.98 ([1](benchmarks/a1000/edgenext_small_part1-a1000/classify.md) + [2](benchmarks/a1000/edgenext_small_part2-a1000/classify.md)) | 30.17 ([1](benchmarks/c1200/edgenext_small_part1-c1200/classify.md) + [2](benchmarks/c1200/edgenext_small_part2-c1200/classify.md)) |
| `edgenext_x_small` | Image classification | 1x3x256x256 | 2 | 23.76 ([1](benchmarks/a1000/edgenext_x_small_part1-a1000/classify.md) + [2](benchmarks/a1000/edgenext_x_small_part2-a1000/classify.md)) | 35.04 ([1](benchmarks/c1200/edgenext_x_small_part1-c1200/classify.md) + [2](benchmarks/c1200/edgenext_x_small_part2-c1200/classify.md)) |
| `edgenext_xx_small` | Image classification | 1x3x256x256 | 1 | [29.42](benchmarks/a1000/edgenext_xx_small-a1000/classify.md) | [44.55](benchmarks/c1200/edgenext_xx_small-c1200/classify.md) |

Each package runs with random inputs and batch size 1. After one warm-up, a monotonic clock on the board measures only `bsnn_run` and `bsnn_wait`. Input copies, explicit memory synchronization and CPU pre- and post-processing are excluded. Each of three rounds averages N calls. The reported latency is the median of the three round means. Equivalent FPS is 1000 divided by latency in milliseconds. Single-package rates use the unrounded latency. Split-model sums use the displayed millisecond values. Stability is measured separately. For split models, each package contributes its independently measured latency once. This sum excludes inter-stage processing and repeated calls. It does not measure full task throughput. [Method](./evaluator/README.md)

## Accuracy

| Model | Dataset | Metric | FP32 (ONNX Runtime) | NX-3000-D008-M (INT8) | NX-5000-D016-M (INT8) |
|-|-|-|-:|-:|-:|
| `edgenext_base` | ImageNet-1k val (100 images) | Top-1 / Top-5 (%) | 77.0 / 95.0 | 72.0 / 94.0 | 70.0 / 94.0 |
| `edgenext_small` | ImageNet-1k val (100 images) | Top-1 / Top-5 (%) | 75.0 / 92.0 | 76.0 / 92.0 | 76.0 / 92.0 |
| `edgenext_x_small` | ImageNet-1k val (100 images) | Top-1 / Top-5 (%) | 74.0 / 91.0 | 72.0 / 90.0 | 64.0 / 90.0 |
| `edgenext_xx_small` | ImageNet-1k val (100 images) | Top-1 / Top-5 (%) | 62.0 / 86.0 | 60.0 / 80.0 | 60.0 / 81.0 |

The NX-3000-D008-M and FP32 results for `edgenext_base` use the same 100 images, resized to a short side of 292 pixels and center-cropped to 256 × 256. The NX-5000-D016-M values are from the previous evaluation. These subset results are not directly comparable with full ImageNet validation scores. See the [evaluation method and image list](./evaluator/README.md).

## Model packages

| Platform | Model | Package directories (execution order) | Size | Config | Report |
|-|-|-|-:|-|-|
| NX-3000-D008-M | `edgenext_base` | `edgenext_base_part1-a1000` → `edgenext_base_part2-a1000` | 67.9 MiB | [1](conversion/configs/a1000/edgenext_base_part1-a1000/classify.yaml) [2](conversion/configs/a1000/edgenext_base_part2-a1000/classify.yaml) | [1](benchmarks/a1000/edgenext_base_part1-a1000/classify.md) [2](benchmarks/a1000/edgenext_base_part2-a1000/classify.md) |
| NX-5000-D016-M | `edgenext_base` | `edgenext_base_part1-c1200` → `edgenext_base_part2-c1200` | 78.3 MiB | [1](conversion/configs/c1200/edgenext_base_part1-c1200/classify.yaml) [2](conversion/configs/c1200/edgenext_base_part2-c1200/classify.yaml) | [1](benchmarks/c1200/edgenext_base_part1-c1200/classify.md) [2](benchmarks/c1200/edgenext_base_part2-c1200/classify.md) |
| NX-3000-D008-M | `edgenext_small` | `edgenext_small_part1-a1000` → `edgenext_small_part2-a1000` | 32.5 MiB | [1](conversion/configs/a1000/edgenext_small_part1-a1000/classify.yaml) [2](conversion/configs/a1000/edgenext_small_part2-a1000/classify.yaml) | [1](benchmarks/a1000/edgenext_small_part1-a1000/classify.md) [2](benchmarks/a1000/edgenext_small_part2-a1000/classify.md) |
| NX-5000-D016-M | `edgenext_small` | `edgenext_small_part1-c1200` → `edgenext_small_part2-c1200` | 35.9 MiB | [1](conversion/configs/c1200/edgenext_small_part1-c1200/classify.yaml) [2](conversion/configs/c1200/edgenext_small_part2-c1200/classify.yaml) | [1](benchmarks/c1200/edgenext_small_part1-c1200/classify.md) [2](benchmarks/c1200/edgenext_small_part2-c1200/classify.md) |
| NX-3000-D008-M | `edgenext_x_small` | `edgenext_x_small_part1-a1000` → `edgenext_x_small_part2-a1000` | 19.7 MiB | [1](conversion/configs/a1000/edgenext_x_small_part1-a1000/classify.yaml) [2](conversion/configs/a1000/edgenext_x_small_part2-a1000/classify.yaml) | [1](benchmarks/a1000/edgenext_x_small_part1-a1000/classify.md) [2](benchmarks/a1000/edgenext_x_small_part2-a1000/classify.md) |
| NX-5000-D016-M | `edgenext_x_small` | `edgenext_x_small_part1-c1200` → `edgenext_x_small_part2-c1200` | 22.1 MiB | [1](conversion/configs/c1200/edgenext_x_small_part1-c1200/classify.yaml) [2](conversion/configs/c1200/edgenext_x_small_part2-c1200/classify.yaml) | [1](benchmarks/c1200/edgenext_x_small_part1-c1200/classify.md) [2](benchmarks/c1200/edgenext_x_small_part2-c1200/classify.md) |
| NX-3000-D008-M | `edgenext_xx_small` | `edgenext_xx_small-a1000` | 12.6 MiB | [1](conversion/configs/a1000/edgenext_xx_small-a1000/classify.yaml) | [1](benchmarks/a1000/edgenext_xx_small-a1000/classify.md) |
| NX-5000-D016-M | `edgenext_xx_small` | `edgenext_xx_small-c1200` | 15.6 MiB | [1](conversion/configs/c1200/edgenext_xx_small-c1200/classify.yaml) | [1](benchmarks/c1200/edgenext_xx_small-c1200/classify.md) |

The model packages are stored in this repository under `model/<chip>/<package>/` and can be used on the board right after cloning. Run `sh tools/verify.sh --chip <chip> <model>` to check every file against the SHA256 in `manifest.yaml`.

## Layout

```text
.
├── README.md / README_cn.md
├── LICENSE                                # MIT
├── manifest.yaml                          # model index and per-file SHA256
├── model/<chip>/<package>/                # compiled model packages
├── conversion/                            # export scripts and compile configs
├── benchmarks/<chip>/<package>/<task>.md  # per-package test report
├── runtime/{common,cpp,python}/           # Python and C++ samples, shared headers
├── evaluator/                             # benchmark and accuracy instructions
├── test_data/                             # sample inputs and reference outputs
├── tools/                                 # zoo.py, verify / run / benchmark scripts, bsnn_bench
```

## Quick start

NX-3000-D008-M and NX-5000-D016-M support all four variants. Run the commands below on the target board from the repository root.

Install libbsnnrt 0.13.0, PyBSNN, Python 3, NumPy, opencv-python and PyYAML on the board. The benchmark also requires a C++17 compiler (g++) and the libbsnnrt and libbsrpc development files. Building the C++ demo requires CMake.

Check the board installation with `python3 -c "import pybsnn"`. To install PyBSNN, obtain a wheel matching the board image, Python ABI and libbsnnrt from the corresponding SDK release. Copy it to the board. The repository does not include a wheel.

```bash
read -r -p "PyBSNN wheel path: " PYBSNN_WHEEL
sh tools/install_pybsnn.sh "$PYBSNN_WHEEL"
```

The following example uses `edgenext_base`. The `chain` command runs both stages in sequence and requantizes the intermediate tensor. The `benchmark.sh` script measures each stage separately. The table reports equivalent FPS based on the sum of the two stage latencies.

```bash
CHIP=a1000  # NX-3000-D008-M: a1000, NX-5000-D016-M: c1200
python3 tools/zoo.py list
sh tools/verify.sh --chip "$CHIP" edgenext_base
python3 tools/zoo.py chain edgenext_base --chip "$CHIP" --loops 3
sh tools/benchmark.sh edgenext_base --chip "$CHIP"
```

The Python and C++ image classification demos below use the single-stage `edgenext_xx_small` model by default.

```bash
# Python sample (PyBSNN)
(cd runtime/python && python3 pybsnn_demo.py)

# C++ sample (native build on the board)
sh tools/build.sh
(cd runtime/cpp && bash run_demo.sh)
```

To compile the models yourself, see [conversion/README.md](./conversion/README.md).

## License

The code and documentation in this repository are licensed under the MIT License, see [LICENSE](./LICENSE).

The models are derived from the third-party projects and datasets below. Use and redistribution of the compiled models must also follow their licenses:

| Component | Source | License |
|-|-|-|
| Model code | [mmaaz60/EdgeNeXt](https://github.com/mmaaz60/EdgeNeXt) | MIT |
| Weights | [timm `edgenext_*`](https://github.com/huggingface/pytorch-image-models) | Apache-2.0 |
| Training data | [ImageNet-1k (non-commercial research use)](https://image-net.org/download) | Non-commercial research |
