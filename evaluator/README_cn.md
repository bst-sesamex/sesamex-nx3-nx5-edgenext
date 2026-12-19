[English](./README.md) | 简体中文

# EdgeNeXt 评测说明

本文说明本仓库性能与精度数据的测试方法。

## 准备

- 板卡：NX-3000-D008-M 或 NX-5000-D016-M，已安装 libbsnnrt 0.13.0 与 PyBSNN。
- `model/<芯片>/` 下的模型包已通过 `sh tools/verify.sh --chip <芯片>` 校验。
- 精度评测：板端 Python 3 及 numpy、opencv-python；主机端 onnxruntime（FP32 参考）。

## NPU 推理基准

2026-12-18 · libbsnnrt 0.13.0 · 固件 master-v8.0.0 · 自动选核。

| 板卡 | 系统 | 内核 | bstnpu 驱动 |
|---|---|---|---|
| NX-3000-D008-M | 2.1.0_20261117-001338_371859 | 5.10.59+2.0.0-rt52 | 0.1.5 |
| NX-5000-D016-M | V2.1.1_20261210-224245_391612 | 6.1.64-rt17 | 0.2.3 |

每个模型包使用随机输入，batch 为 1。首次预热后，在板端用单调时钟仅测量 `bsnn_run` 和 `bsnn_wait`，不计输入复制、显式内存同步及 CPU 前后处理。每轮执行 N 次并计算平均时延，取 3 轮平均时延的中位数。折算 FPS 为 1000 除以时延（毫秒）。多段模型按每个包独立测得的时延各计一次后求和，未计入段间处理和重复调用。此值不能代表完整任务吞吐量。

先独立探测两次调用的平均时延。低于 15 ms、15 至不足 80 ms、80 至不足 300 ms、300 ms 及以上分别使用 50、20、8、3 次。单包折算速率由工具使用未舍入时延计算。多包使用各段报告中的毫秒值相加。稳定性测试另行连续运行至少 5 秒，按执行状态统计调用次数。数字链接指向逐包报告。本次测试不验证精度。

| 模型 | 包数 | NX-3000-D008-M (ms / FPS) | NX-5000-D016-M (ms / FPS) |
|---|---:|---:|---:|
| `edgenext_base` | 2 | 74.180 / 13.48 ([1](../benchmarks/a1000/edgenext_base_part1-a1000/classify.md) [2](../benchmarks/a1000/edgenext_base_part2-a1000/classify.md)) | 51.172 / 19.54 ([1](../benchmarks/c1200/edgenext_base_part1-c1200/classify.md) [2](../benchmarks/c1200/edgenext_base_part2-c1200/classify.md)) |
| `edgenext_small` | 2 | 47.661 / 20.98 ([1](../benchmarks/a1000/edgenext_small_part1-a1000/classify.md) [2](../benchmarks/a1000/edgenext_small_part2-a1000/classify.md)) | 33.144 / 30.17 ([1](../benchmarks/c1200/edgenext_small_part1-c1200/classify.md) [2](../benchmarks/c1200/edgenext_small_part2-c1200/classify.md)) |
| `edgenext_x_small` | 2 | 42.088 / 23.76 ([1](../benchmarks/a1000/edgenext_x_small_part1-a1000/classify.md) [2](../benchmarks/a1000/edgenext_x_small_part2-a1000/classify.md)) | 28.541 / 35.04 ([1](../benchmarks/c1200/edgenext_x_small_part1-c1200/classify.md) [2](../benchmarks/c1200/edgenext_x_small_part2-c1200/classify.md)) |
| `edgenext_xx_small` | 1 | 33.996 / 29.42 ([1](../benchmarks/a1000/edgenext_xx_small-a1000/classify.md)) | 22.445 / 44.55 ([1](../benchmarks/c1200/edgenext_xx_small-c1200/classify.md)) |

### 复测步骤

在目标板安装 g++（C++17）、libbsnnrt 和 libbsrpc 开发文件。从仓库根目录在 Bash 中执行，按板卡选择一个平台。

```bash
CHIP=a1000  # NX-3000-D008-M: a1000, NX-5000-D016-M: c1200
sh tools/bench/build.sh
sh tools/verify.sh --chip "$CHIP" edgenext_base
sh tools/benchmark.sh edgenext_base --chip "$CHIP"
```

## 精度

| 模型 | 评测集 | 指标 | FP32（ONNX Runtime） | NX-3000-D008-M (INT8) | NX-5000-D016-M (INT8) |
|-|-|-|-:|-:|-:|
| `edgenext_base` | ImageNet-1k val（100 张） | Top-1 / Top-5 (%) | 77.0 / 95.0 | 72.0 / 94.0 | 70.0 / 94.0 |
| `edgenext_small` | ImageNet-1k val（100 张） | Top-1 / Top-5 (%) | 75.0 / 92.0 | 76.0 / 92.0 | 76.0 / 92.0 |
| `edgenext_x_small` | ImageNet-1k val（100 张） | Top-1 / Top-5 (%) | 74.0 / 91.0 | 72.0 / 90.0 | 64.0 / 90.0 |
| `edgenext_xx_small` | ImageNet-1k val（100 张） | Top-1 / Top-5 (%) | 62.0 / 86.0 | 60.0 / 80.0 | 60.0 / 81.0 |

### EdgeNeXt Base 在 Kalos 上的精度评测

2026-12-18 使用下方清单中的 100 张图像分别评测 NX-3000-D008-M 和 FP32。NX-5000-D016-M 数据沿用此前的评测结果。NX-5000-D016-M 分包报告中的 FP32 数值属于该次历史评测，表中 Base 的 FP32 数值与本次 NX-3000-D008-M 评测配套。测速使用随机输入，精度评测使用带标签的图像。

1. 使用 OpenCV 双线性插值等比例缩放，将短边调整为 292 像素，再中心裁剪至 256 × 256。板端输入为 BGR 平面 UINT8。浮点 ONNX 输入为 RGB，各像素值转为 FP32 后除以 256。
2. 在 NX-3000-D008-M 上依次运行 `part1` 和 `part2`。将第一段输出按 1/2048 反量化，再按第二段输入尺度 0.125 重新量化为 INT8。使用 PyBSNN 已反量化的输出时，直接执行重新量化。
3. 取第二段的前 1,000 个有效分类分数，按分数降序排列，同分时类别编号小的优先。真实类别排在首位的有 72 张，排在前五位的有 94 张。FP32 参考使用 ONNX Runtime 1.19.2。

C++ 示例使用上述缩放方式。Python 示例的 `preprocess` 默认将短边缩放至 256 像素。复现表中数据时，请使用 292 像素的短边和 256 × 256 的中心裁剪。

### 评测集

- ImageNet-1k：[imagenet_val100.txt](./imagenet_val100.txt) 列出的 100 张验证集图像（文件名与类别号）。将其放在同一目录，文件名保留 synset 前缀。

数据集不随本仓库提供，请从官方渠道按其许可获取。
