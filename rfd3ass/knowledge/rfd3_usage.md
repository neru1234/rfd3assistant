---
title: RFD3 (RFdiffusion3) 使用指南
author: txtpower community
created: 2024-01-01
updated: 2024-01-02
tags:
  - foundry
  - rfd3
  - protein-design
  - usage
---

# RFD3 (RFdiffusion3) 使用指南

RFdiffusion3 (RFD3) 是一种扩散方法，可以在复杂约束条件下设计蛋白质结构。本指南将详细介绍 RFD3 的使用方法、参数和最佳实践。

## 安装方法

### 安装所有模型（推荐）

请参考 [RFD3 项目概述](./rfd3_overview.md) 中的安装说明。

### 仅安装 RFD3

```bash
pip install rc-foundry[rfd3]
```

### 下载 RFD3 模型权重

```bash
foundry install rfd3 --checkpoint-dir <path/to/ckpt/dir>
```

### 氢键条件（可选）

如果您想在设计中使用氢键条件，需要安装 HBPLUS：

1. 从以下链接下载 HBPLUS：https://www.ebi.ac.uk/thornton-srv/software/HBPLUS/download.html（免费可用）
2. 按照以下说明安装：https://www.ebi.ac.uk/thornton-srv/software/HBPLUS/install.html
3. 在 `foundry/.env` 文件中更新 `HBPLUS_PATH`，指向您的 `hbplus` 可执行文件路径

## 推理计算基础

在 RFD3 中，YAML 或 JSON 文件用于指定推理计算的设置，而配置选项用于提供其他信息，例如您要使用的检查点文件的位置和名称。

### 推理设置

推理 '设置' 是您如何约束推理计算的方式，例如指定您希望设计的输出部分（contig）和指定系统中存在的对称性（symmetry）。这些设置存储在 YAML 或 JSON 文件中，由 RFD3 解释。

使用这种输入规范允许您在同一个文件中定义不同类型的推理计算，并且可以通过命令行运行文件中定义的所有计算类型，或指定您要运行的特定计算。

### 作业配置

一旦您在 JSON 或 YAML 文件中设置了所有要用于约束推理运行的设置，就可以使用以 `rfd3 design` 开头的命令运行作业，然后包括不同的 '配置选项'。您必须包括定义推理运行的 YAML/JSON 文件的路径和输出目录：

```bash
rfd3 design inputs=/path/to/your/yaml/or/json/file out_dir=/path/to/your/output/directory ckpt_path=/path/to/an/rfd3_checkpoint_file.pt
```

### 输出文件

在推理计算结束时，您将在指定的目录中看到几个输出文件。至少（如果您没有更改任何设置以包含更多输出），您将为每个设计留下一个 JSON 和一个压缩的 CIF 文件（.cif.gz）。文件的名称如下：

```
<name of the json or yaml file>_<settings group name>_<batch_number>_model_n.<suffix>
```

其中 n 是设计编号，设计的编号从 0 开始。

例如，如果我的 JSON 文件名为 rfd3_example.json，只运行了一个批次，并且其中有一组名为 example_1 的设置，我会得到如下名称的文件：

```
rfd3_example_example_1_0_model_0.cif.gz
rfd3_example_example_1_0_model_0.json
rfd3_example_example_1_0_model_1.cif.gz
rfd3_example_example_1_0_model_1.json
...
```

## 命令行参数

### 必需的命令行参数

- `out_dir` — 存储推理运行输出文件的目录。如果目录不存在，将创建它。此设置仅指定输出文件将存储的位置，而不是各种输出文件的命名。
- `inputs` — 定义推理约束的 JSON 或 YAML 文件的路径和文件名。

### 其他有用的命令行参数

- `n_batches` — 每个输入键生成的批次数（默认：1）。
- `diffusion_batch_size` — 每批的扩散样本（设计）数（默认：8）。如果 `n_batches=1` 且 `diffusion_batch_size=8`，则从推理运行中生成 8 个设计。
- `specification` — 每个示例 InputSpecification 的 JSON 覆盖（默认：`{}`）。例如，您可以运行 `rfd3 design inputs=null specification.length=200` 来快速调试创建 200 长度的蛋白质。
- `inference_sampler.num_timesteps` — 采样的扩散时间步长（默认：200）。
- `inference_sampler.step_scale` — 缩放扩散步长；更高 → 多样性更少，更可设计（默认：1.5）。
- `low_memory_mode` — 内存高效的分词模式；如果 GPU RAM 紧张，设置 `True`（默认：False）。
- `ckpt_path` — 要使用的检查点路径和文件名的字符串（默认：rfd3）。
- `skip_existing` — 跳过在指定的 `out_dir` 中已经存在的任何输出文件（默认：True）。
- `global_prefix` — 此设置允许您将输出文件名称的开头从输入 JSON 或 YAML 文件的名称更改为您自己的字符串（默认：null）。
- `dump_trajectories` — 如果为 True，轨迹文件也会保存到指定的输出目录（默认：False）。
- `prevalidate_inputs` — 在运行推理之前检查输入是否有效（默认：False）。

### 其他 CLI 选项

- `json_keys_subset` — 允许用户仅提取输入文件中提供的 JSON 键的子集（默认：null）。
- `inference_sampler.kind` — 将此值更改为 symmetry（默认：default）以打开推理采样器的对称模式。
- `inference_sampler.cfg_features` — 指定的值（选项为 active donor, active_acceptor, 或 ref_atomwise_rasa）为无分类器引导设置为 0。无分类器引导是扩散模型如何在不训练单独分类器的情况下将计算导向条件的方法。
- `inference_sampler.use_classifier_free_guidance` — 如果设置为 True，RFD3 可以使用无分类器引导来引导系统朝向条件，而无需训练单独的分类器（默认：False）。
- `inference_sampler.cfg_t_max` — 应用无分类器引导到推理运行的最大时间（默认：null）。
- `inference_sampler.cfg_scale` — 控制无分类器引导调整的影响（默认：1.5）。
- `inference_sampler.center_option` — 指定如何在推理运行期间居中坐标，以确保结构围绕特定点对齐。选项包括：
  - `all` — （默认）使用所有原子的质心（COM）
  - `motif` — 使用具有固定坐标的基序原子的 COM
  - `diffuse` — 使用不属于基序原子的所有固定坐标的 COM
- `inference_sampler.s_trans` — 推理期间增强的平移噪声尺度（默认：1.0）。
- `allow_realignment` — 如果设置为 True（默认：False），则可以基于给定基序的位置在推理期间重新对齐噪声结构。
- `noise_scale` — 此参数设置推理期间噪声的缩放（默认 1.003）。较小的值将导致系统中的噪声较少，从而导致输出的多样性减少。
- `p` — 确定噪声调度的 '形状'（默认：7）。
- `gamma_0` — 此值（默认：0.6）影响 RFD3 设计的多样性。较低的值增加可设计性但减少多样性。
- `gamma_min` — 控制何时使用 gamma_0，如果 t>gamma_min，则 gamma_0 用作 gamma 的值，这会影响 RFD3 设计的多样性。
- `s_jitter_origin` — 控制用于 '抖动' 基序偏移的高斯分布的标准偏差（默认：0.0，无抖动）。
- `cleanup_guideposts` — 设置为 False（默认：True）以保存推理期间使用的路标，有关更多信息，请参阅调试建议。
- `cleanup_virtual_atoms` — 设置为 False（默认：True）以保存有关推理期间使用的扩散虚拟原子的信息。
- `read_sequence_from_sequence_head` — 在训练期间使用，不建议更改此设置（默认：True）。
- `output_full_json` — 将所有规范信息输出到为每个设计创建的 JSON 文件中（默认：True）。
- `dump_prediction_metadata_json` — 如果为 True，则推理运行的元数据将包含在输出 JSON 文件中（默认：True）。
- `align_trajectory_structures` — 对齐输出轨迹中的结构（默认：False）。

## 输入规范字段

| 字段 | 类型 | 描述 |
|------|------|------|
| `input` | `str` | PDB/CIF 的路径和文件名。如果提供 contig+length，则必需。 |
| `contig` | `InputSelection` | （只能传递 contig 字符串。）索引基序规范，例如，`"A1-80,10,\0,B5-12"`。 |
| `unindex` | `InputSelection` | （只能传递 contig 字符串或字典。）未索引的基序组件，指定的残基可以在最终序列中的任何位置。 |
| `length` | `str` | 总设计长度约束；`"min-max"` 或指定长度的整数。 |
| `ligand` | `str` | 配体（通过 RSCB PDB 的化学成分名称）或索引。 |
| `cif_parser_args` | `dict` | CIF 加载器的可选参数。 |
| `extra` | `dict` | 额外的元数据（例如，日志）。当前选项包括 `sampled_contig`。 |
| `dialect` | `int` | `2`=新（默认），`1`=遗留。 |
| `select_fixed_atoms` | `InputSelection` | 具有固定坐标的原子。 |
| `select_unfixed_sequence` | `InputSelection` | 序列可以更改的位置。默认为 `True` - 所有输入区域都有固定序列。 |
| `select_buried` / `select_partially_buried` / `select_exposed` | `InputSelection` | 分别为掩埋、部分掩埋和暴露条件的 RASA（相对可及表面积）选择。 |
| `select_hbond_donor` / `select_hbond_acceptor` | `InputSelection` | 原子级供体/受体标志。 |
| `select_hotspots` | `InputSelection` | 原子级或残基级热点。 |
| `redesign_motif_sidechains` | `bool` | 固定骨架，重新设计基序（输入结构）的侧链。 |
| `symmetry` | `SymmetryConfig` | 对称性配置。 |
| `ori_token` | `list[float]` | `[x,y,z]` 原点覆盖，控制设计结构的质心（COM）放置。 |
| `infer_ori_strategy` | `str` | `"com"` 或 `"hotspots"`。 |
| `plddt_enhanced` | `bool` | 默认 `True`。启用 pLDDT（预测的局部距离差异测试）增强。 |
| `is_non_loopy` | `bool \| None` | 默认 `None`。如果 `True`/`False`，生成的输出结构具有更少/更多的环。 |
| `partial_t` | `float` | 部分扩散的噪声（Å），启用部分扩散（设置噪声水平）。推荐值为 5.0-15.0 Å。 |

## InputSelection 迷你语言

标记为 `InputSelection` 的字段接受布尔值、contig 样式字符串或字典。字典是最具表现力的，也可以使用简写值，如 `ALL`、`TIP` 或 `BKBN`：

```yaml
select_fixed_atoms:
  A1-2: BKBN # 等同于 'N,CA,C,O'
  A3: N,CA,C,O,CB  # 通过原子名称指定特定原子
  B5-7: ALL # 选择 B5、B6 和 B7 中的所有原子
  B10: TIP  # 选择残基的常见尖端原子（constants.py）
  LIG: ''  # 选择没有原子（即解除固定名为 `LIG` 的配体的原子）
```

## Contig 字符串

'contig 字符串' 是包含残基信息的字符串，用于上面表格中的许多设置。以下是一些格式细节：

- 字符串中包含的不同信息部分用逗号分隔
- 残基范围通过起始和结束残基之间的破折号（`-`）指定
- 链断裂用 `\0` 表示
- 链标签在数字前的残基数或范围来自输入结构
- 数字前没有链标签的残基数或范围将被设计。如果给出范围，设计区域的长度将在指定范围内均匀随机。

例如：

```yaml
my_calculation: 
    input: path/to/my/input.pdb
    contig: A40-60,70,A120-170,A203,\0,B3-45,60-80
```

- `A40-60`：设计将以输入结构 A 链的 40-60 残基开始。
- `70`：RFD3 将设计一条正好 70 残基的链，连接到 A60
- `A120-170`：RFD3 将在最后设计的残基和残基 A120 之间创建键，然后包含来自输入结构的残基 A120-A170。
- `A203`：将在 A170 和 A203 之间创建键，A203 将在最终结构中。然而，残基 A171-A202 将不在最终结构中。
- `\0`：链断裂。在输出结构中，A203 和 B3 之间没有肽键
- `B3-B45`：残基 B3 到 B45 取自输入结构。
- `60-80`：在 B45 之后添加一个设计区域，长度在 60 到 80 残基之间。

## 输入选项详情

### 未索引详情

未索引的原子始终是固定的，除非在 select_fixed_atoms 选项中另有指定。在任何未索引的残基中，至少需要固定一个原子。

要指定设计的未索引区域，您可以：

- 使用字符串列出未索引组件和断裂发生的位置。
- 如果要固定这些残基的特定原子，请使用字典；未固定的原子不会从输入中复制（它们将被扩散）。

未索引组件之间的断裂遵循您习惯的 contig 约定。例如：`"A244,A274,A320,A329,A375"` 列出了多个未索引组件；内部 "断点" 被推断并记录。

### 部分扩散

重要：部分扩散（partial_t）不会直接更改推理过程中反转的时间步数。它设置添加回的噪声的标准偏差。此值是非线性的，因此建议从相对较小的值（2Å）开始并逐渐提高。

要启用部分扩散，您可以为任何示例传递 partial_t。这设置采样器的噪声水平（以埃为单位）：

- specification.partial_t 参数可以从您的 JSON/YAML 输入文件中指定
- 部分扩散将像正常情况一样固定/解除固定配体和核酸，默认情况下它将固定非蛋白质组件，必须明确指定。
- 默认情况下，将记录 ca-aligned ca_rmsd_to_input。
- 当前，部分扩散基于 partial_t 对推理计划进行子集化，因此 inference_sampler.num_timesteps 将影响使用的步数，但它不等于使用的步数。

### CIF 解析器选项

cif_parser_args 设置可在输入 JSON 或 YAML 文件中包含，接受多个可能的值作为字典：

- `cache_dir`：指定缓存文件存储目录的路径的字符串（默认：null）。
- `load_from_cache`：布尔值，指定是否应从缓存加载数据（默认：True）。
- `save_to_cache`：布尔值，指定是否应将数据保存到缓存（默认：True）。
- `fix_arginines`：布尔值，指定是否应固定精氨酸残基（默认：False）。
- `add_missing_atoms`：布尔值，指定是否应自动添加缺失的原子（默认：False）。
- `remove_ccds`：要删除的 CCD（化学成分字典）键的列表（默认：[]）。
- `hydrogen_policy`：指定如何处理氢的字符串。当前选项是 remove。（默认：remove）。
- `extra_fields`：这些可选字段可以通过查看 AtomWorks 的 parser.py 文件找到。

### 选择固定原子

select_fixed_atoms 输入设置可以接受布尔值、字典或 contig 字符串作为输入：

- `True`：从输入文件中提取的所有原子（例如，通过 contig）在 3D 空间中固定
- `False`：从输入文件中提取的所有原子在 3D 空间中不固定
- `contig 字符串`：请参阅 Contig Strings 部分了解格式。为此设置指定 contig 字符串允许指定要在 3D 空间中固定的多个组件。此字符串应仅引用输入中的残基。链断裂对此设置无关紧要。
- `字典`：允许指定残基内要固定在 3D 空间中的特定原子。例如，`{"A1": "N,CA,C,O,CB", "A2-10": "BKBN"}` 固定残基 1 和 2 的骨架和 CB，以及残基 3-10 的所有原子。

## 快速开始示例

### JSON 输入的基本结构

```json
{
    "spec-1": {  // 第一个设计配置
      "input": "<path/to/pdb>",
      "contig": "50-80,/0,A1-100",  // 扩散 A 链中 50-80 长度的单体并选择输入 pdb 中的 A1 -> A100 索引以具有固定坐标和序列  
      "select_unfixed_sequence": "A20-35", // 将输入中的选定索引转换为具有未固定序列（输入变为 atom14）。
      "ligand": "HAX,OAA",  // 根据输入中的 res 名称选择配体 HAX 和 OAA
    },
    "spec-2": {
      // ... 第二个（独立）设计配置的参数。 
    }
}
```

### 运行推理

```bash
rfd3 design out_dir=<path/to/outdir> inputs=<path/to/inputs>
```

## 不同应用的示例

### 1. 蛋白质-蛋白质界面设计

```json
{
    "insulinr": {
        "input": "./input_pdbs/4zxb_cropped.pdb",
        "contig": "40-120,/0,E6-155",
        "length": "190-270",
        "select_hotspots": {
            "E64": "CD2,CZ",
            "E88": "CG,CZ",
            "E96": "CD1,CZ"
        },
        "infer_ori_strategy": "hotspots",
        "is_non_loopy": true
    }
}
```

### 2. 核酸结合剂设计

#### 双链 DNA 结合剂示例

```json
{
    "dsDNA_basic": { 
        "input": "./input_pdbs/1bna.pdb",
        "contig": "A1-10,/0,B15-24,/0,120-130",
        "length": "140-150",
        "ori_token": [24,20,10],
        "is_non_loopy": true
    }
}
```

#### 单链 DNA 结合剂示例（G-四联体）

```json
{
    "ssDNA_basic": {
        "input": "./input_pdbs/5o4d.pdb",
        "contig": "A1-23,/0,120-130",
        "length": "143-153",
        "ori_token": [-5,-10,8],
        "is_non_loopy": true
    }
}
```

#### RNA 结合剂示例

```json
{
    "RNA_basic": {
        "input": "./input_pdbs/1q75.pdb",
        "contig": "A1-15,/0,120-130",
        "length": "135-145",
        "ori_token": [15,2,-4],
        "is_non_loopy": true
    }   
}
```

### 3. 部分扩散示例

```json
{
    "partial_diffusion": {
        "input": "./input_pdbs/7v11.pdb", 
        "ligand": "OQO", 
        "partial_t": 15.0,
        "contig": "A431",
        "unindex": "A572-573",
        "select_fixed_atoms": {
            "A431": "TIP",
            "A572": "BKBN",
            "A573": "BKBN"
        }
    }
}
```

## 调试建议

- 对于未索引的脚手架，可以使用选项 `cleanup_guideposts=False` 来保留模型的路标输出。路标基于是否向模型泄漏了它们的相对索引，以单独的链形式保存：例如，对于 unindex=A11-12,A22，您应该看到 A11 和 A12 在一条链上索引在一起，而 A22 在自己的链上，表明模型被告知 A11 和 A12 在序列中紧挨着，但它们与 A22 的距离未知。
- 要查看完整的 14 个扩散的虚拟原子，可以使用 `cleanup_virtual_atoms=False`。默认情况下，为了下游处理，它们会被丢弃。
- 要查看轨迹，可以使用 `dump_trajectories=True`。如果输出看起来奇怪但配置正确，或者如果您想制作很酷的 gif，这可能会很有用！轨迹没有序列标签，包含虚拟原子。

## FAQ / 注意事项

### 我可以指导二级结构吗？

目前不能 - 在未来的模型中我们可能会这样做，但是，您可以使用 `is_non_loopy: true` 来减少环。我们发现这会产生更多的螺旋和更少的环（以及更少的片层）。

### 我每次都需要 select_fixed_atoms 和 select_unfixed_sequence 吗？

不。当输入存在时，默认值适用。

### 为什么会出现 "Input provided but unused"？

这表明您提供了输入 pdb / cif（不是 `input: null`），但没有 contig、unindex、ligand 和/或 partial_t。

### 记录的 bfactors 是什么意思？

RFD3 的序列头在输出结构中记录其对每个令牌的置信度，您可以在 `pymol` 中运行 `spectrum b` 来查看它。它通常不意味着什么，但如果熵高（序列分配不确定），可以让您了解模型是否已经分布广泛。

## 训练和微调

### 数据集配置

#### PDB 训练

要在 PDB 上训练：

1. 按照 [AtomWorks 文档](https://rosettacommons.github.io/atomworks/latest/mirrors.html) 设置 PDB 和 CCD 镜像
2. 更新 [路径配置](/models/rfd3/configs/paths/)，指向元数据 parquet 的正确基本目录
3. 在 `.env` 文件中设置 `PDB_MIRROR` 和 `CCD_PATH` 变量

#### 自定义数据集

RFD3 通过 AtomWorks 支持任意结构文件数据集进行训练和微调。

### 运行训练

设置 Hydra 配置后，启动训练运行：

```bash
uv run python models/rfd3/src/rfd3/train.py experiment=pretrain ckpt_path=<path/to/ckpt>
```

提供 `ckpt_path=null`（默认）将以新权重开始。

### 分布式训练

要使用分布式训练，可以使用如下命令（我们使用 Lightning Fabric 来处理 ddp）：

```bash
EFFECTIVE_BATCH_SIZE=16
DEVICES_PER_NODE= #INSERT NUMBER OF DEVICES PER NODE
NNODES = # INSERT NUMBER OF NODES
GRAD_ACCUM_STEPS=$((EFFECTIVE_BATCH_SIZE / (DEVICES_PER_NODE * NNODES)))
uv run python models/rfd3/src/rfd3/train.py \
    experiment=pretrain \
    trainer.devices_per_node=$DEVICES_PER_NODE \
    trainer.num_nodes=$SLURM_NNODES \
    trainer.grad_accum_steps=$GRAD_ACCUM_STEPS"
```