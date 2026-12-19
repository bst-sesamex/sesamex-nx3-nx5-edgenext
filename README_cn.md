[English](./README.md) | 简体中文

# EdgeNeXt

适用平台为 **NX-3000-D008-M** 和 **NX-5000-D016-M**。

EdgeNeXt ImageNet-1k 图像分类（xx_small / x_small / small / base）。模型由 BSTNNX 8.3.1 为这两个平台编译。本仓库提供编译后的模型包、Python 与 C++ 示例、转换配置和测试报告。

## 概述

- **任务**：图像分类
- **论文**：https://arxiv.org/abs/2206.10589
- **上游实现**：[mmaaz60/EdgeNeXt](https://github.com/mmaaz60/EdgeNeXt), [timm](https://github.com/huggingface/pytorch-image-models)
- **工具链**：BSTNNX 8.3.1 (`8.3.1-de1720ad`)
- **板端运行时**：libbsnnrt 0.13.0
训练代码不包含在本仓库中。

### 部署说明

- 输入为 256 × 256 的 BGR 平面图像（UINT8）。模型已包含 ImageNet 均值和标准差归一化，NPU 输入级完成 BGR 到 RGB 的转换。
- 最后一段输出 1,000 个 INT16 分类分数。按模型包中的量化参数反量化后，在 CPU 上计算 Softmax 和 Top-K。
- `edgenext_x_small`、`edgenext_small`、`edgenext_base` 在 `stages.2/blocks.4` 处拆为 `part1` 与 `part2` 两段。

### 上游预训练权重下载

- 官方预训练权重（通过 `timm` 下载 `edgenext_xx_small` / `edgenext_x_small` / `edgenext_small` / `edgenext_base`）：https://huggingface.co/timm （上游发布页：https://github.com/mmaaz60/EdgeNeXt/releases ）

## 支持的模型

| 模型 | 任务 | 输入 | 段数 | NX-3000-D008-M (FPS) | NX-5000-D016-M (FPS) |
|-|-|-|-:|-:|-:|
| `edgenext_base` | 图像分类 | 1x3x256x256 | 2 | 13.48 ([1](benchmarks/a1000/edgenext_base_part1-a1000/classify.md) + [2](benchmarks/a1000/edgenext_base_part2-a1000/classify.md)) | 19.54 ([1](benchmarks/c1200/edgenext_base_part1-c1200/classify.md) + [2](benchmarks/c1200/edgenext_base_part2-c1200/classify.md)) |
| `edgenext_small` | 图像分类 | 1x3x256x256 | 2 | 20.98 ([1](benchmarks/a1000/edgenext_small_part1-a1000/classify.md) + [2](benchmarks/a1000/edgenext_small_part2-a1000/classify.md)) | 30.17 ([1](benchmarks/c1200/edgenext_small_part1-c1200/classify.md) + [2](benchmarks/c1200/edgenext_small_part2-c1200/classify.md)) |
| `edgenext_x_small` | 图像分类 | 1x3x256x256 | 2 | 23.76 ([1](benchmarks/a1000/edgenext_x_small_part1-a1000/classify.md) + [2](benchmarks/a1000/edgenext_x_small_part2-a1000/classify.md)) | 35.04 ([1](benchmarks/c1200/edgenext_x_small_part1-c1200/classify.md) + [2](benchmarks/c1200/edgenext_x_small_part2-c1200/classify.md)) |
| `edgenext_xx_small` | 图像分类 | 1x3x256x256 | 1 | [29.42](benchmarks/a1000/edgenext_xx_small-a1000/classify.md) | [44.55](benchmarks/c1200/edgenext_xx_small-c1200/classify.md) |

每个模型包使用随机输入，batch 为 1。首次预热后，在板端用单调时钟仅测量 `bsnn_run` 和 `bsnn_wait`，不计输入复制、显式内存同步及 CPU 前后处理。每轮执行 N 次并计算平均时延，取 3 轮平均时延的中位数。折算 FPS 为 1000 除以时延（毫秒）。单包速率采用工具未舍入的时延换算，分段合计采用报告中各段的毫秒值。稳定性测试独立计数。多段模型按每个包独立测得的时延各计一次后求和，未计入段间处理和重复调用。此值不能代表完整任务吞吐量。 [测试方法](./evaluator/README_cn.md)

## 精度

| 模型 | 评测集 | 指标 | FP32（ONNX Runtime） | NX-3000-D008-M (INT8) | NX-5000-D016-M (INT8) |
|-|-|-|-:|-:|-:|
| `edgenext_base` | ImageNet-1k val（100 张） | Top-1 / Top-5 (%) | 77.0 / 95.0 | 72.0 / 94.0 | 70.0 / 94.0 |
| `edgenext_small` | ImageNet-1k val（100 张） | Top-1 / Top-5 (%) | 75.0 / 92.0 | 76.0 / 92.0 | 76.0 / 92.0 |
| `edgenext_x_small` | ImageNet-1k val（100 张） | Top-1 / Top-5 (%) | 74.0 / 91.0 | 72.0 / 90.0 | 64.0 / 90.0 |
| `edgenext_xx_small` | ImageNet-1k val（100 张） | Top-1 / Top-5 (%) | 62.0 / 86.0 | 60.0 / 80.0 | 60.0 / 81.0 |

`edgenext_base` 的 NX-3000-D008-M 和 FP32 结果使用同一批 100 张图像，短边缩放至 292 像素后中心裁剪至 256 × 256。NX-5000-D016-M 数据沿用此前的评测结果。子集精度不能直接与 ImageNet 全量验证集精度比较。详见[评测方法与图像清单](./evaluator/README_cn.md)。

## 模型包

| 平台 | 模型 | 包目录（按执行顺序） | 大小 | 编译配置 | 测试报告 |
|-|-|-|-:|-|-|
| NX-3000-D008-M | `edgenext_base` | `edgenext_base_part1-a1000` → `edgenext_base_part2-a1000` | 67.9 MiB | [1](conversion/configs/a1000/edgenext_base_part1-a1000/classify.yaml) [2](conversion/configs/a1000/edgenext_base_part2-a1000/classify.yaml) | [1](benchmarks/a1000/edgenext_base_part1-a1000/classify.md) [2](benchmarks/a1000/edgenext_base_part2-a1000/classify.md) |
| NX-5000-D016-M | `edgenext_base` | `edgenext_base_part1-c1200` → `edgenext_base_part2-c1200` | 78.3 MiB | [1](conversion/configs/c1200/edgenext_base_part1-c1200/classify.yaml) [2](conversion/configs/c1200/edgenext_base_part2-c1200/classify.yaml) | [1](benchmarks/c1200/edgenext_base_part1-c1200/classify.md) [2](benchmarks/c1200/edgenext_base_part2-c1200/classify.md) |
| NX-3000-D008-M | `edgenext_small` | `edgenext_small_part1-a1000` → `edgenext_small_part2-a1000` | 32.5 MiB | [1](conversion/configs/a1000/edgenext_small_part1-a1000/classify.yaml) [2](conversion/configs/a1000/edgenext_small_part2-a1000/classify.yaml) | [1](benchmarks/a1000/edgenext_small_part1-a1000/classify.md) [2](benchmarks/a1000/edgenext_small_part2-a1000/classify.md) |
| NX-5000-D016-M | `edgenext_small` | `edgenext_small_part1-c1200` → `edgenext_small_part2-c1200` | 35.9 MiB | [1](conversion/configs/c1200/edgenext_small_part1-c1200/classify.yaml) [2](conversion/configs/c1200/edgenext_small_part2-c1200/classify.yaml) | [1](benchmarks/c1200/edgenext_small_part1-c1200/classify.md) [2](benchmarks/c1200/edgenext_small_part2-c1200/classify.md) |
| NX-3000-D008-M | `edgenext_x_small` | `edgenext_x_small_part1-a1000` → `edgenext_x_small_part2-a1000` | 19.7 MiB | [1](conversion/configs/a1000/edgenext_x_small_part1-a1000/classify.yaml) [2](conversion/configs/a1000/edgenext_x_small_part2-a1000/classify.yaml) | [1](benchmarks/a1000/edgenext_x_small_part1-a1000/classify.md) [2](benchmarks/a1000/edgenext_x_small_part2-a1000/classify.md) |
| NX-5000-D016-M | `edgenext_x_small` | `edgenext_x_small_part1-c1200` → `edgenext_x_small_part2-c1200` | 22.1 MiB | [1](conversion/configs/c1200/edgenext_x_small_part1-c1200/classify.yaml) [2](conversion/configs/c1200/edgenext_x_small_part2-c1200/classify.yaml) | [1](benchmarks/c1200/edgenext_x_small_part1-c1200/classify.md) [2](benchmarks/c1200/edgenext_x_small_part2-c1200/classify.md) |
| NX-3000-D008-M | `edgenext_xx_small` | `edgenext_xx_small-a1000` | 12.6 MiB | [1](conversion/configs/a1000/edgenext_xx_small-a1000/classify.yaml) | [1](benchmarks/a1000/edgenext_xx_small-a1000/classify.md) |
| NX-5000-D016-M | `edgenext_xx_small` | `edgenext_xx_small-c1200` | 15.6 MiB | [1](conversion/configs/c1200/edgenext_xx_small-c1200/classify.yaml) | [1](benchmarks/c1200/edgenext_xx_small-c1200/classify.md) |

模型包在本仓库 `model/<芯片>/<包目录>/` 下，克隆后可直接在板端使用。执行 `sh tools/verify.sh --chip <芯片> <模型>` 按 `manifest.yaml` 校验每个文件的 SHA256。

## 目录结构

```text
.
├── README.md / README_cn.md
├── LICENSE                                # MIT 许可
├── manifest.yaml                          # 模型索引与逐文件 SHA256
├── model/<chip>/<package>/                # 编译后的模型包
├── conversion/                            # 导出脚本与编译配置
├── benchmarks/<chip>/<package>/<task>.md  # 逐包测试报告
├── runtime/{common,cpp,python}/           # Python 与 C++ 示例、公共头文件
├── evaluator/                             # 性能与精度评测说明
├── test_data/                             # 示例输入与参考输出
├── tools/                                 # zoo.py、校验 / 运行 / 测速脚本、bsnn_bench
```

## 快速开始

NX-3000-D008-M 和 NX-5000-D016-M 均支持上表中的四个型号。请在目标板上从仓库根目录执行以下命令。

板端需要：libbsnnrt 0.13.0 与 PyBSNN，Python 3 及 numpy、opencv-python、PyYAML，分段测速需要支持 C++17 的 g++ 以及 libbsnnrt 和 libbsrpc 的开发文件。编译 C++ 示例还需要 CMake。

在板端执行 `python3 -c "import pybsnn"` 检查依赖。若未安装，请从目标板系统镜像配套的 SDK 发布包获取匹配 Python ABI 和 libbsnnrt 的 wheel，复制到板端后执行以下命令。仓库不含 wheel。

```bash
read -r -p "PyBSNN wheel path: " PYBSNN_WHEEL
sh tools/install_pybsnn.sh "$PYBSNN_WHEEL"
```

以下命令以 `edgenext_base` 为例。`chain` 按顺序执行两段并对中间结果重新量化。`benchmark.sh` 分别测量每段的 NPU 耗时，表中的折算 FPS 由两段耗时之和计算。

```bash
CHIP=a1000  # NX-3000-D008-M: a1000, NX-5000-D016-M: c1200
python3 tools/zoo.py list
sh tools/verify.sh --chip "$CHIP" edgenext_base
python3 tools/zoo.py chain edgenext_base --chip "$CHIP" --loops 3
sh tools/benchmark.sh edgenext_base --chip "$CHIP"
```

以下 Python 和 C++ 图像分类示例默认运行单段模型 `edgenext_xx_small`。

```bash
# Python 示例（PyBSNN）
(cd runtime/python && python3 pybsnn_demo.py)

# C++ 示例（板端原生编译）
sh tools/build.sh
(cd runtime/cpp && bash run_demo.sh)
```

自行转换与编译模型见 [conversion/README_cn.md](./conversion/README_cn.md)。

## 许可

本仓库的代码与文档采用 MIT 许可，见 [LICENSE](./LICENSE)。

模型源自下列第三方项目与数据集，使用、再分发编译后的模型时须同时遵守其许可：

| 组件 | 来源 | 许可 |
|-|-|-|
| 模型代码 | [mmaaz60/EdgeNeXt](https://github.com/mmaaz60/EdgeNeXt) | MIT |
| 权重 | [timm `edgenext_*`](https://github.com/huggingface/pytorch-image-models) | Apache-2.0 |
| 训练数据 | [ImageNet-1k (non-commercial research use)](https://image-net.org/download) | Non-commercial research |
