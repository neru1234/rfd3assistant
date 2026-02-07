---
title: RF3 (RosettaFold3) 使用指南
author: txtpower community
created: 2024-01-01
updated: 2024-01-02
tags:
  - foundry
  - rf3
  - protein-folding
  - usage
---

# RF3 (RosettaFold3) 使用指南

RF3 (RosettaFold3) 是一种结构预测神经网络，缩小了与闭源 AF-3 和开源替代方案之间的差距。本指南将详细介绍 RF3 的使用方法和参数。

## 安装方法

### 安装所有模型（推荐）

请参考 [RFD3 项目概述](./rfd3_overview.md) 中的安装说明。

### 下载 RF3 模型权重

我们提供三个模型检查点：

| 模型 | 训练截止日期 | 描述 |
|------|--------------|------|
| **Latest** | 01/24 | 最新模型，包含预印本中的错误修复和改进 |
| **Preprint** | 01/24 | 原始预印本模型 |
| **Benchmark** | 09/21 | 用于与其他具有相同日期截止的模型进行基准测试 |

### 下载最新模型（推荐）

```bash
wget http://files.ipd.uw.edu/pub/rf3/rf3_foundry_01_24_latest.ckpt
```

### 下载预印本模型

```bash
wget http://files.ipd.uw.edu/pub/rf3/rf3_foundry_01_24_preprint.ckpt
```

### 下载基准模型 (09/21)

```bash
wget http://files.ipd.uw.edu/pub/rf3/rf3_foundry_09_21_preprint.ckpt
```

## 运行推理

### 基本命令

```bash
rf3 fold inputs='tests/data/5vht_from_json.json'
```

### 指定检查点

```bash
rf3 fold inputs='tests/data/5vht_from_json.json' ckpt_path='/path/to/rf3_921.pt'
```

### 直接使用 Hydra 入口点

```bash
python models/rf3/src/rf3/inference.py inputs='tests/data/5vht_from_json.json'
```

## 输出文件

运行命令后，您应该会看到几个输出：

- `5vht_from_json_metrics.csv` — 此示例的整体置信度指标
- `5vht_from_json.score` - 此示例的更细粒度置信度指标
- `5vht_from_json_model_0.cif.gz` - 第一个扩散种子的压缩模型预测（PyMol 可以直接打开 `.gz` 文件）
- `5vht_from_json_model_1.cif.gz` - 第二个扩散种子的压缩模型预测
- ...

## 常见场景

### 使用 MSA 折叠

RF3 支持 `.a3m` 和 `.fasta` 文件作为输入 MSA 格式；推荐使用 `.a3m`。

#### 示例 JSON 配置

```json
{
    "name": "example_with_msa",
    "components": [
        {
            "seq": "AINRLQLVATLVEREV(MSE)RYTPAGVPIVNCLLSYSGQA(MSE)EAQAARQVEFSIEALGAGK(MSE)ASVLDRIAPGTVLECVGFLARKHRSSKALVFHISGLEHHHHHH",
            "msa_path": "/path/to/msa.a3m",
            "chain_id": "A"
        }
    ]
}
```

#### 运行示例

```bash
rf3 fold inputs='../../docs/releases/rf3/examples/3en2_from_json_with_msa.json'
```

### 折叠多个输入

当运行多个预测时，**启动成本**（导入库、加载模型、初始化 CUDA）通常比实际预测本身花费的时间要长得多。

#### 解决方案：批处理

您可以在单个命令中处理多个输入，以分摊启动成本。可以通过三种方式提供多个输入：

1. **在单个 JSON 文件中** - 在一个配置中定义多个示例
2. **通过 CLI `inputs` 参数** - 使用 Hydra 列表语法指定多个文件
3. **通过兼容输入的文件夹** - 处理目录中的所有 CIF/PDB/JSON 文件

#### 示例：单个 JSON 中的多个示例

```json
[
    {
        "name": "multiple_examples_from_json(1)",
        "components": [
            {
                "seq": "MNAKEIVVHALRLLENGDARGWCDLFHPEGVLEYPYPPPGYKTRFEGRETIWAHMRLFPEYMTIRFTDVQFYETADPDLAIGEFHGDGVHTVSGGKLAADYISVLRTRDGQILLYRLFFNPLRVLEPLGLEHHHHHH",
                "chain_id": "A"
            },
            {
                "smiles": "O=C1OCC(=C1)C5C4(C(O)CC3C(CCC2CC(O)CCC23C)C4(O)CC5)C"
            }
        ]
    },
    {
        "name": "multiple_examples_from_json(2)",
        "components": [
            {
                "seq": "GSGVSLGQALLILSVAALLGTTVEEAVKRALWLKTKLGVSLEQAARTLSVAAYLGTTVEEAVKRALKLKTKLGVSLEQALLILFAAAALGTTVEEAVKRALKLKTKLGVSLEQALLILWTAVELGTTVEEAVKRALKLTTKLG",
                "chain_id": "A"
            },
            {
                "ccd_code": "MG"
            }
        ]
    }
]
```

#### 运行示例

```bash
rf3 fold inputs='../../docs/releases/rf3/examples/multiple_examples_from_json.json'
```

### 折叠任意生物分子

包含任意生物分子的复杂组装体可以通过遵循 RCSB 约定的 `.cif` 或 `.pdb` 文件轻松折叠。

#### 示例 JSON 配置

```json
[
    {
        "name": "7o1r_from_json",
        "components": [
            {
                "seq": "MKSLSFSLALGFGSTLVYSAPSPSSGWQAPGPNDVRAPCPMLNTLANHGFLPHDGKGITVNKTIDALGSALNIDANLSTLLFGFAATTNPQPNATFFDLDHLSRHNILEHDASLSRQDSYFGPADVFNEAVFNQTKSFWTGDIIDVQMAANARIVRLLTSNLTNPEYSLSDLGSAFSIGESAAYIGILGDKKSATVPKSWVEYLFENERLPYELGFKRPNDPFTTDDLGDLSTQIINAQHFPQSPGKVEKRGDTRCPYGYH",
                "msa_path": "../../docs/releases/rf3/examples/msas/7o1r_A.a3m.gz",
                "chain_id": "A"
            },
            {
                // 单个自由浮动的镁离子
                // 我们将使用来自 CCD 的原子名称
                // 如果未指定 `chain_id`，我们将确定性地生成一个（例如，"B"，因为上面存在 "A"）
                // 如果您的配体在 CCD 中，首选此格式
                "ccd_code": "MG"
            },
            {
                // 我们通过 SDF 从 CCD 提供血红素（HEME）；我们也可以使用 CIF 文件
                // 我们将自动命名原子（SDF 文件不指定原子名称）
                "path": "../../docs/releases/rf3/examples/ligands/HEM.sdf"
            },
            {
                // 我们通过 SMILES 提供咪唑环（IMD）
                // 我们将自动命名原子
                "smiles": "[nH]1cc[nH+]c1"
            },
        ],
    }
]
```

### 使用共价修饰折叠

#### 示例 JSON 配置

```json
[
    {
        "name": "7o1r_from_json_with_covalent_modification",
        "components": [
            {
                "seq": "MKSLSFSLALGFGSTLVYSAPSPSSGWQAPGPNDVRAPCPMLNTLANHGFLPHDGKGITVNKTIDALGSALNIDANLSTLLFGFAATTNPQPNATFFDLDHLSRHNILEHDASLSRQDSYFGPADVFNEAVFNQTKSFWTGDIIDVQMAANARIVRLLTSNLTNPEYSLSDLGSAFSIGESAAYIGILGDKKSATVPKSWVEYLFENERLPYELGFKRPNDPFTTDDLGDLSTQIINAQHFPQSPGKVEKRGDTRCPYGYH",
                "msa_path": "../../docs/releases/rf3/examples/msas/7o1r_A.a3m.gz",
                "chain_id": "A"
            },
            {
                "ccd_code": "MG"
            },
            {
                // 我们通过 CIF 文件提供一个糖，完全控制键和原子名称（因为我们使用 CIF 文件中的原子名称）
                "path": "../../docs/releases/rf3/examples/ligands/NAG.cif"
            },
            {
                "path": "../../docs/releases/rf3/examples/ligands/HEM.sdf"
            },
            {
                "smiles": "[nH]1cc[nH+]c1"
            },
            {
                // 我们通过 CCD 提供另一个糖，使用规范原子名称
                "ccd_code": "NAG",
                "chain_id": "F"
            }
        ],
        "bonds": [
            // 我们可以直接目标 CCD 示例上的 C1
            ["A/ASN/133/ND2", "F/NAG/1/C1"], 
            // 自定义 CIF 示例的情况更复杂。
            // 我们必须确定参与键的原子的原子名称，并且还必须指定残基名称和残基索引
            // `L:0`、`L:1` 等是保证不冲突的残基名称，用于自定义小分子；如果未指定不同的残基名称，我们将自动以这种方式命名自定义小分子
            // 如果提供的残基名称在 CCD 中存在，在解析期间我们将尝试从 CCD 加载它，这通常会导致处理错误
            // 还请注意，此示例 CIF 中的残基索引是 0 索引的，而上面的 CCD 中是 1 索引的
            ["A/ASN/161/ND2", "C/L:0/0/C1"] 
        ]
    }
]
```

### 使用模板折叠

RF3 通过在训练期间包含显式原子级、真实模板而偏离了先前的结构预测模型。

#### 示例：模板化聚合物（蛋白质 / DNA / RNA）

```json
[
    {
        "name": "7xli_template_antigen",
        "components": [
            {
                "path": "../../docs/releases/rf3/examples/templates/7xli_chain_A.cif"
            },
            {
                "path": "../../docs/releases/rf3/examples/templates/7xli_chain_B.cif"
            }
        ],
        "template_selection": ["A", "B/*/1-42", "B/*/49-63", "B/*/71-102", "B/*/108-125"]
    }
]
```

## 命令行参数

### 基本参数

- **`inputs`** *(必需)*: 预测文件（CIF/PDB/JSON）的路径或预测文件列表；如果给定目录，将预测该目录中的所有 CIF/PDB 文件。要指定文件/目录列表，使用 Hydra 的列表语法：`foo="[path_1.cif, path_2.json, path_3.pdb]"`

- **`inference_engine`** *(必需)*: 要使用的推理配置。例如，`rf3`，使用标准结构预测模型。默认为 `rf3`。

- **`ckpt_path`** *(可选)*: 检查点文件的路径。默认为当前 "最佳模型"，存储在 `/net/software` 中的符号链接中

- **`residue_renaming_dict`** *(可选)*: 残基重命名字典，以避免 CCD 冲突，以 Hydra 格式给出（例如，`foo="{'ALA': 'L:1'}`）。

- **`skip_existing`** *(可选)*: 是否跳过 `out_dir` 中已存在适当命名的输出结构的预测。默认为 False（不跳过；而是覆盖）。

### 模型控制参数

- **`early_stopping_plddt_threshold`** *(可选)*: 单个回收后估计的平均全原子 pLDDT 值，将触发该预测的提前退出。默认为 `0.5`。使用此标志可以**显著**提高结构吞吐量（10-20x）。

- **`n_recycles`** *(可选)*: 主干内的回收次数。默认为 10。

- **`diffusion_batch_size`** *(可选)*: 集成中输出结构的数量，从相同的模型种子和 Pairformer 的前向传递中绘制。默认为 5。

- **`num_steps`** *(可选)*: 扩散模块采样的步数。标准是 200；我们看到 50 步性能没有下降，但速度有显著（>2x）提高。默认为 200。

- **`seed`** *(可选)*: 模型种子。使用不同的模型种子多次运行推理是生成输出多样性的最佳且最昂贵的方法。默认为训练种子（通常是 42）。

### 高级结构控制参数

- **`ground_truth_conformer_selection`** *(可选)*: 应使用真实构象而不是生成构象的残基的选择语法。使用 `AtomSelection` 格式。

- **`template_selection`** *(可选)*: 为聚合物和非聚合物提供令牌级模板的选择语法。使用 `AtomSelection` 格式。

- **`cyclic_chains`** *(可选)*: 应环化的链 ID 列表。如果给定 cif，模型将自动检测环化。

### 输出控制参数

- **`out_dir`** *(可选)*: 保存预测结构的位置。输出文件将与输入结构同名，或使用规范中的 `name` 字段（如果存在）。默认为当前目录 (`./`)。

- **`dump_predictions`** *(可选)*: 是否将输出保存为 CIF 文件（相对于仅 `.score` 文件）。默认为 True。

- **`dump_trajectories`** *(可选)*: 是否转储去噪轨迹。默认为 False。去噪轨迹保存到磁盘需要大量内存和 CPU；除非需要少数结构，否则我们不建议转储它们。

- **`one_model_per_file`** *(可选)*: 是否将来自一个扩散批处理的多个结构保存为同一文件中的单独模型或单独的文件。默认为 False（一个文件包含多个模型）。

- **`annotate_b_factor_with_plddt`** *(可选)*: 是否注释原子级 pLDDT，覆盖 CIF 输出中的 `b_factor` 列（在 mmCIF 文件中全名是 `b_iso_or_equiv`）。默认为 False。

## 查看预测结构

使用以下代码查看 AtomWorks 预测的结构：

```python
from atomworks.io.utils.visualize import view
from atomworks.io import parse

# 在 atomworks（或 PyMol 等）中查看
out = parse("path/to/prediction.cif.gz")
atom_array = out["assemblies"]["1"][0]
# （如果在笔记本中）
view(atom_array)
```

### 其他查看选项

- 像正常一样在 PyMol 中查看，或使用 `pymol_remote`
- 使用 `view_pymol()` 函数直接进行 PyMol 集成