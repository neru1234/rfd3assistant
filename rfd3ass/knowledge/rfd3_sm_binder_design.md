---
title: RFD3 小分子结合剂设计指南
author: rfd3ass community
created: 2024-01-01
updated: 2024-01-02
tags:
  - rfd3
  - small-molecule
  - binder-design
  - protein-design
  - usage
---

# RFdiffusion3 — 小分子结合剂设计示例

## 运行示例

如果您想运行以下示例，位于此目录中的 `sm_binder_design.json` 包含示例代码。您可以通过以下方式运行它：

```bash
rfd3 design out_dir=inference_outputs/sm_binder/0 
ckpt_path=/path/to/rfd3_latest.ckpt 
inputs=./sm_binder_design.json
```

或者，如果您克隆了仓库而不是使用 `pip install`：

```bash
python path/to/foundry/models/rfd3/src/rfd3/run_inference.py 
out_dir=inference_outputs/sm_binder/0 
ckpt_path=/path/to/rfd3_latest.ckpt 
inputs=./sm_binder_design.json 
```

批量运行这些示例的脚本也在 `run_inf_tutorial.sh` 中提供。

不同示例的输入文件在 `foundry/models/rfd3/docs/input_pdbs` 中提供。

## 针对配体 IAI 的小分子结合剂示例（不同 RASA 条件）

RFD3 还能够设计与小分子结合的蛋白质。以下是一些可能有用的输入：

- `input`：包含小分子的 PDB 或 CIF 文件
- `ligand`：文件中配体的 3 字母代码
- `length`：生成的蛋白质应该有多长（可以是范围）
- `select_fixed_atoms`：选择配体中哪些原子应该固定到 PDB 中的坐标
- `select_exposed`：选择配体中哪些原子不应该埋在设计的蛋白质中（暴露于溶剂）
- `select_buried`：选择配体中哪些原子应该埋在设计的蛋白质中

## 示例配置

```json
{
    "buried": {
        "input": "./input_pdbs/IAI.pdb",
        "length": "180-180",
        "ligand": "IAI",
        "select_fixed_atoms": {
            "IAI": ""
        },
        "select_buried": {
            "IAI": "C22,C23,C25,C24,C21,C20,N13,C15,C16,N14,C19,C11,N12,C18,C17,N9,O8,C4,C1,N3,C10,N5,C7,C2,C6,N27,O26,C33,C29,C32,O31,C30,N28"
        }
    },
    "partial": {
        "input": "./input_pdbs/IAI.pdb",
        "ligand": "IAI",
        "length": "180-180",
        "select_fixed_atoms": {
            "IAI": ""
        },
        "select_exposed": {
            "IAI": "C22,C23,C25,C24,C21,C20,N13,C15,C16,N14,C19,C11,N12,C18,C17"
        },
        "select_buried": {
            "IAI": "N9,O8,C4,C1,N3,C10,N5,C7,C2,C6,N27,O26,C33,C29,C32,O31,C30,N28"
        }
    }
}
```