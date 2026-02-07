---
title: RFD3 蛋白质结合剂设计指南
author: rfd3ass community
created: 2024-01-01
updated: 2024-01-02
tags:
  - rfd3
  - protein-binder
  - ppi-design
  - protein-design
  - usage
---

# RFdiffusion3 — 蛋白质结合剂设计示例

RFD3 是一种高效的蛋白质结合剂设计工具。要使用 RFD3 制作蛋白质结合剂，必须指定以下参数：

- `input`：您想要结合的结构的 PDB 或 CIF 文件
- `contig`：要制作的结合剂的长度范围（表示为范围）以及要考虑的目标文件中的哪些残基
- `infer_ori_strategy`：RFD3 如何决定相对于目标放置生成的蛋白质结合剂的原点。我们发现使用 "hotspots" 策略效果最佳
- `select_hotspots`：目标上哪些原子应该被结合（目标上的残基和这些残基中的原子的字典）

此外，我们强烈建议使用以下设置，这鼓励模型进行更结构化的设计：

- `is_non_loopy`: true

我们还建议以下命令行覆盖：`inference_sampler.step_scale=3`（默认为 1.5）和
`inference_sampler.gamma_0=0.2`（默认为 0.6）。增加 `step_scale` 并减少 `gamma_0` 会产生更低温度的设计，这大大提高了 PPI 设计能力。

## 运行示例

如果您想运行以下示例，位于此目录中的 `protein_binder_design.json` 包含示例代码。您可以通过以下方式运行它：

```bash
rfd3 design out_dir=inference_outputs/protein_binder/0 
ckpt_path=/path/to/rfd3_latest.ckpt 
inputs=./protein_binder_design.json 
inference_sampler.step_scale=3 
inference_sampler.gamma_0=0.2
```

或者，如果您克隆了仓库而不是使用 `pip install`：

```bash
python path/to/foundry/models/rfd3/src/rfd3/run_inference.py 
out_dir=inference_outputs/protein_binder/0 
ckpt_path=/path/to/rfd3_latest.ckpt 
inputs=./protein_binder_design.json 
inference_sampler.step_scale=3 
inference_sampler.gamma_0=0.2
```

批量运行这些示例的脚本也在 `run_inf_tutorial.sh` 中提供。

不同示例的输入文件在 `foundry/models/rfd3/docs/input_pdbs` 中提供。

## 示例配置

```json
{
    "insulinr": {
        "dialect": 2,
        "infer_ori_strategy": "hotspots",
        "input": "input_pdbs/4zxb_cropped.pdb",
        "contig": "40-120,/0,E6-155",
        "select_hotspots": {
            "E64": "CD2,CZ",
            "E88": "CG,CZ",
            "E96": "CD1,CZ",
            },
        "is_non_loopy": true
    },
    "pdl1": {
        "dialect": 2,
        "infer_ori_strategy": "hotspots",
        "input": "input_pdbs/5o45_cropped.pdb",
        "contig": "50-120,/0,A17-131",
        "select_hotspots": {
            "A56": "CG,OH",
            "A115": "CG,SD",
            "A123": "CD2,OH",
       },
        "is_non_loopy": true
    }
}
```