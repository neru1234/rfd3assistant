---
title: RFD3 酶设计指南
author: rfd3ass community
created: 2024-01-01
updated: 2024-01-02
tags:
  - rfd3
  - enzyme-design
  - protein-design
  - usage
---

# RFdiffusion3 — 酶设计示例

RFD3 包含多个用于酶设计的参数和选项：

- `input`：包含输入理论酶的 pdb 或 cif 文件
- `ligand`：要包含的任何配体残基名称（逗号分隔）
- `unindex`：哪些残基的索引应该由模型推断而不是预先指定
- `length`：生成蛋白质的长度范围
- `select_fixed_atoms`：指示哪些原子应该固定的字典（可以使用 ALL、BKBN 或 TIP 分别表示残基中的所有原子、仅骨架原子和仅尖端原子）

## 运行示例

如果您想运行以下示例，位于此目录中的 `enzyme_design.json` 包含示例代码。您可以通过以下方式运行它：

```bash
rfd3 design out_dir=inference_outputs/enzyme/0 
ckpt_path=/path/to/rfd3_latest.ckpt 
inputs=./enzyme_design.json
```

或者，如果您克隆了仓库而不是使用 `pip install`：

```bash
python path/to/foundry/models/rfd3/src/rfd3/run_inference.py 
out_dir=inference_outputs/enzyme/0 
ckpt_path=/path/to/rfd3_latest.ckpt 
inputs=./enzyme_design.json 
```

批量运行这些示例的脚本也在 `run_inf_tutorial.sh` 中提供。

不同示例的输入文件在 `foundry/models/rfd3/docs/input_pdbs` 中提供。

## 示例配置

```json
{
    "M0255_1mg5_unfixed": {
        "input": "./input_pdbs/M0255_1mg5.pdb", 
        "ligand": "NAI,ACT",
        "unindex": "A108,A139,A152,A156",
        "length": "180-200",
        "select_fixed_atoms": {
            "A108": "ND2,CG",
            "A139": "OG,CB,CA",
            "A152": "OH,CZ",
            "A156": "NZ,CE,CD",
            "ACT": "OXT",
            "NAI": ""
        }
    }
}
```