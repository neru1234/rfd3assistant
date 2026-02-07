---
title: RFD3 对称性设计指南
author: rfd3ass community
created: 2024-01-01
updated: 2024-01-02
tags:
  - rfd3
  - symmetry
  - protein-design
  - usage
---

# RFD3 对称性概述

## 在输入规范中指定对称性

对称性配置在输入 JSON 或 YAML 文件中指定，嵌套在其自己的特定配置下。对称性特定配置具有以下内容：

```json
"symmetry": {
    "id": "C3",
    "is_unsym_motif": "Y1-11,Z16-25",
    "is_symmetric_motif": true

}
```

```yaml
symmetry:
    id: "C3"
    is_unsym_motif: "Y1-11,Z16-25"
    is_symmetric_motif: true
```

- `id`                : 对称组 ID；例如，"C3" 表示具有 3 个亚基的环状蛋白质，"D2" 表示具有 2 个亚基的二面体蛋白质。请注意，目前仅支持 C 和 D 对称类型。
- `is_unsym_motif`    : 不应对称化的 contig/配体名称的逗号分隔字符串列表（例如，DNA 链）。如果未提供，则假设所有基序都将被对称化。有关详细信息，请参阅 [具有基序的设计](#designs-with-motifs) 部分。
- `is_symmetric_motif`: 输入基序是否对称的布尔值。目前仅支持对称输入基序，因此默认值为 `true`。

## 示例命令

您可以运行以下示例命令：

```bash
./src/modelhub/inference.py inference_sampler.kind=symmetry out_dir=logs/inference_outs/sym_demo/0 ckpt_path=$cur_ckpt inputs=./projects/aa_design/tests/test_data/sym_tests.json diffusion_batch_size=1 
```

- `inference_sampler.kind`: 设置 `symmetry` 以开启对称模式。
- `diffusion_batch_size`  : 默认值为 `8`，但由于内存限制，建议将其设置为 `1` 用于对称性。
- `low_memory_mode`       : 此外，如果您有内存限制（例如，"CUDA error: out of memory"），可以将其设置为 `True`。但是，这会显著减慢推理速度。

## 无条件多聚体设计

如上所述，我们目前仅支持 C 和 D 对称类型。

以下提供了对称类型的一般概述以及如何运行的示例：

### 环状

**默认值：**

```json
{
    "uncond_C5": {
        "length": 100,
        "is_non_loopy": true,
        "symmetry": {
            "id": "C5"
        }
    }
}
```

### 二面体

**默认值：**

```json
{
    "uncond_D4": { 
        "length": 50,
        "is_non_loopy": true,
        "symmetry": {
            "id": "D4"
        }
    }
}
```

## 具有基序的设计

如上所述，对称采样目前仅支持围绕原点预对称化的基序。因此，`is_symmetric_motif` 默认设置为 `true`。

以下是不同对称基序脚手架的示例 JSON 规范。您还可以在 `docs/input_pdbs/symmetry_examples` 中找到相应的输入 PDB。虽然我们只提供 JSON 示例，但您也可以使用 YAML 来实现以下所有内容。

这些示例描述的任务如下：

- unindexed_C2_1j79, unindexed_C2_1e3v: 
  对称酶活性位点的未索引基序脚手架。基序位于亚基内；无亚基间基序。
- indexed_unsym_C2_1bfr:
  由对称酶持有单个活性位点的索引基序脚手架。`is_unsym_motif` 指定不应对称化的配体。
- uncond_unsym_C3_6t8h:
  围绕 DNA 螺旋的 C3 蛋白质的无条件生成。DNA 链是基序。`is_unsym_motif` 指定不应对称化的 DNA 链。

## 示例配置

```json
{
    "unindexed_C2_1j79": {
        "symmetry": {
            "id": "C2",
            "is_symmetric_motif": true
        },
        "input": "input_pdbs/symmetry_examples/1j79_C2.pdb",
        "ligand": "ORO,ZN",
        "unindex": "A250",
        "length": 130,
        "select_fixed_atoms": {
            "A250": "OD1,CG"
        }
    },
    "unindexed_C2_1e3v": {
        "symmetry": {
            "id": "C2",
            "is_symmetric_motif": true
        },
        "input": "input_pdbs/symmetry_examples/1e3v_C2.pdb",
        "ligand": "DXC",
        "unindex": "A16,A40,A100,A103",
        "length": 80,
        "select_fixed_atoms": {
            "A16": "OH,CZ,CE1,CE2",
            "A40": "OD2,CG",
            "A100": "N,CA,C,CB",
            "A103": "OD2,CG"
        }
    },
    "indexed_unsym_C2_1bfr": {
        "symmetry": {
            "id": "C2",
            "is_symmetric_motif": true,
            "is_unsym_motif": "HEM"
        },
        "input": "input_pdbs/symmetry_examples/1bfr_C2.pdb",
        "ligand": "HEM",
        "contig": "51,M52,80",
        "length": null,
        "select_fixed_atoms": {
            "M52": "CG,SD,CE"
        }
    },
    "unsym_C3_6t8h": {
        "symmetry": {
            "id": "C3",
            "is_symmetric_motif": true,
            "is_unsym_motif": "Y1-11,Z16-25"
        },
        "input": "input_pdbs/symmetry_examples/6t8h_C3.pdb",
        "contig": "150-150,/0,Y1-11,/0,Z16-25",
        "length": null,
        "is_non_loopy": true
    }
}
```