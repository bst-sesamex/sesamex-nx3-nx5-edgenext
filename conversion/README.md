English | [简体中文](./README_cn.md)

# EdgeNeXt model conversion

The packages under `model/` are compiled from the configs in `configs/` with the BSTNNX 8.3.1 toolchain (`bstnnx_run`, compiler version `8.3.1-de1720ad`). Training code is not part of this repository.

## Upstream pretrained weights

- Official checkpoints via `timm` (`edgenext_xx_small`, `edgenext_x_small`, `edgenext_small`, `edgenext_base`): https://huggingface.co/timm (upstream: https://github.com/mmaaz60/EdgeNeXt/releases)

## Steps

1. **Float model.** The float ONNX used for every released package is included under `assets/` and referenced by `model_path` in its config. The scripts below export it again from the upstream checkpoint if needed.
2. **Calibration data.** Calibration data is not included. Place the calibration data in the directory specified by `input_data_set_path` (column *Calibration input* below): images for `image_folder_data_reader`, `.npy` files for `npy_folder_data_reader`. Configs marked *random* use `random_data_reader` and need no data. For split models, the calibration data of a later part is the quantized output of the previous part on the same inputs.
3. **Compile**　Run the following commands from the repository root on a host with BSTNNX 8.3.1.

```bash
cd conversion
bstnnx_run --config configs/a1000/edgenext_base_part1-a1000/classify.yaml
bstnnx_run --config configs/a1000/edgenext_base_part2-a1000/classify.yaml
```

4. **Verify the output**　Test the new package in a separate directory. Keep the distributed files and checksums intact. When publishing a new version, update the packages, configs, checksum records and test reports together.

Paths in the scripts and configs are relative to `conversion/`; the export scripts expect the upstream code, checkpoints and intermediate files under `./work/`. Adjust them to your environment.

## Scripts

- [`calibration_list.txt`](./calibration_list.txt)
- [`export_edgenext_npu.py`](./export_edgenext_npu.py): Export timm EdgeNeXt models to 4D ONNX (cross-covariance attention rewritten with 4D operations).

## Configs

| Platform | Package | Config | Float model (`model_path`) | Shipped | Calibration input |
|-|-|-|-|-|-|
| NX-3000-D008-M | `edgenext_base_part1-a1000` | [configs/a1000/edgenext_base_part1-a1000/classify.yaml](configs/a1000/edgenext_base_part1-a1000/classify.yaml) | `./assets/edgenext_base_part1/edgenext_base_part1.onnx` | yes | images `./work/calib/imagenet256` |
| NX-3000-D008-M | `edgenext_base_part2-a1000` | [configs/a1000/edgenext_base_part2-a1000/classify.yaml](configs/a1000/edgenext_base_part2-a1000/classify.yaml) | `./assets/edgenext_base_part2/edgenext_base_part2.onnx` | yes | .npy `./work/model/CLS_A1000/edgenext_base-a1000/calib_sp2_part2` |
| NX-5000-D016-M | `edgenext_base_part1-c1200` | [configs/c1200/edgenext_base_part1-c1200/classify.yaml](configs/c1200/edgenext_base_part1-c1200/classify.yaml) | `./assets/edgenext_base_part1/edgenext_base_part1.onnx` | yes | images `./work/calib/imagenet256` |
| NX-5000-D016-M | `edgenext_base_part2-c1200` | [configs/c1200/edgenext_base_part2-c1200/classify.yaml](configs/c1200/edgenext_base_part2-c1200/classify.yaml) | `./assets/edgenext_base_part2/edgenext_base_part2.onnx` | yes | .npy `./work/model/CLS_C1200/edgenext_base-c1200/calib_sp2_part2` |
| NX-3000-D008-M | `edgenext_small_part1-a1000` | [configs/a1000/edgenext_small_part1-a1000/classify.yaml](configs/a1000/edgenext_small_part1-a1000/classify.yaml) | `./assets/edgenext_small_part1/edgenext_small_part1.onnx` | yes | images `./work/calib/imagenet256` |
| NX-3000-D008-M | `edgenext_small_part2-a1000` | [configs/a1000/edgenext_small_part2-a1000/classify.yaml](configs/a1000/edgenext_small_part2-a1000/classify.yaml) | `./assets/edgenext_small_part2/edgenext_small_part2.onnx` | yes | .npy `./work/model/CLS_A1000/edgenext_small-a1000/calib_sp2_part2` |
| NX-5000-D016-M | `edgenext_small_part1-c1200` | [configs/c1200/edgenext_small_part1-c1200/classify.yaml](configs/c1200/edgenext_small_part1-c1200/classify.yaml) | `./assets/edgenext_small_part1/edgenext_small_part1.onnx` | yes | images `./work/calib/imagenet256` |
| NX-5000-D016-M | `edgenext_small_part2-c1200` | [configs/c1200/edgenext_small_part2-c1200/classify.yaml](configs/c1200/edgenext_small_part2-c1200/classify.yaml) | `./assets/edgenext_small_part2/edgenext_small_part2.onnx` | yes | .npy `./work/model/CLS_C1200/edgenext_small-c1200/calib_sp2_part2` |
| NX-3000-D008-M | `edgenext_x_small_part1-a1000` | [configs/a1000/edgenext_x_small_part1-a1000/classify.yaml](configs/a1000/edgenext_x_small_part1-a1000/classify.yaml) | `./assets/edgenext_x_small_part1/edgenext_x_small_part1.onnx` | yes | images `./work/calib/imagenet256` |
| NX-3000-D008-M | `edgenext_x_small_part2-a1000` | [configs/a1000/edgenext_x_small_part2-a1000/classify.yaml](configs/a1000/edgenext_x_small_part2-a1000/classify.yaml) | `./assets/edgenext_x_small_part2/edgenext_x_small_part2.onnx` | yes | .npy `./work/model/CLS_A1000/edgenext_x_small-a1000/calib_sp2_part2` |
| NX-5000-D016-M | `edgenext_x_small_part1-c1200` | [configs/c1200/edgenext_x_small_part1-c1200/classify.yaml](configs/c1200/edgenext_x_small_part1-c1200/classify.yaml) | `./assets/edgenext_x_small_part1/edgenext_x_small_part1.onnx` | yes | images `./work/calib/imagenet256` |
| NX-5000-D016-M | `edgenext_x_small_part2-c1200` | [configs/c1200/edgenext_x_small_part2-c1200/classify.yaml](configs/c1200/edgenext_x_small_part2-c1200/classify.yaml) | `./assets/edgenext_x_small_part2/edgenext_x_small_part2.onnx` | yes | .npy `./work/model/CLS_C1200/edgenext_x_small-c1200/calib_sp2_part2` |
| NX-3000-D008-M | `edgenext_xx_small-a1000` | [configs/a1000/edgenext_xx_small-a1000/classify.yaml](configs/a1000/edgenext_xx_small-a1000/classify.yaml) | `./assets/edgenext_xx_small/edgenext_xx_small_npu.onnx` | yes | images `./calibration_images/edgenext_xx_small` |
| NX-5000-D016-M | `edgenext_xx_small-c1200` | [configs/c1200/edgenext_xx_small-c1200/classify.yaml](configs/c1200/edgenext_xx_small-c1200/classify.yaml) | `./assets/edgenext_xx_small/edgenext_xx_small_npu.onnx` | yes | images `./calibration_images/edgenext_xx_small` |

## Input format

`Quant.inputs[].image_process_config` in each config defines the color conversion, mean and scale that the compiled model applies on the NPU. The runtimes feed the raw planar uint8 image described by the package `.meta`; they must not repeat these steps.
