---
title: RFD3 项目概述
author: rfd3ass community
created: 2024-01-01
updated: 2024-01-02
tags:
  - rfd3
  - rfdiffusion3
  - protein-design
  - overview
---

# RFD3 项目概述

RFD3 项目是一个用于蛋白质设计的综合工具和基础设施，由 Rosetta Commons 成员实验室开发。它提供了使用和训练各种蛋白质设计模型的能力，包括设计（RFD3）、反向折叠（ProteinMPNN/LigandMPNN）和蛋白质折叠（RF3）模型。

## 核心功能

- **RFD3 (RFdiffusion3)**：一种扩散方法，可以在复杂约束条件下设计蛋白质结构，支持多种应用场景
- **RF3 (RosettaFold3)**：一种结构预测神经网络，缩小了与闭源 AF-3 和开源替代方案之间的差距
- **MPNN (ProteinMPNN/LigandMPNN)**：轻量级反向折叠模型，可以在约束条件下为骨架设计多样化的序列

## 项目架构

RFD3 项目采用模块化设计，主要组件包括：

1. **核心模型**：RFD3、RF3 和 MPNN 等核心模型，用于蛋白质设计、结构预测和序列设计
2. **输入/输出系统**：处理 PDB/CIF 文件的解析和生成，支持各种输入格式和选项
3. **推理引擎**：实现扩散采样和推理计算，支持各种配置选项和约束条件
4. **知识管理**：处理模型权重的下载和管理，确保模型能够正确加载和使用
5. **工具和实用程序**：提供各种辅助功能，如氢键计算、结构可视化等

## 应用场景

RFD3 项目支持多种蛋白质设计应用场景：

1. **蛋白质-蛋白质界面设计**：设计与其他蛋白质相互作用的蛋白质
2. **核酸结合剂设计**：设计与 DNA 或 RNA 结合的蛋白质
3. **小分子结合剂设计**：设计与小分子结合的蛋白质
4. **酶设计**：设计具有特定催化活性的酶
5. **对称设计**：设计具有对称结构的蛋白质
6. **部分扩散**：对现有蛋白质结构进行局部修改和优化

## 技术特点

- **扩散模型**：RFD3 使用扩散方法进行蛋白质设计，能够处理复杂的约束条件
- **无分类器引导**：支持无分类器引导，无需训练单独的分类器即可引导计算朝向特定条件
- **灵活的输入规范**：使用 YAML 或 JSON 文件指定推理计算的设置，支持多种约束条件和选项
- **模块化设计**：采用模块化设计，便于扩展和定制
- **高性能**：支持批处理和分布式训练，提高计算效率

## 安装方法

### 系统要求

- Python 3.8 或更高版本
- CUDA 兼容的 GPU（推荐，用于加速计算）
- 足够的内存和磁盘空间（用于模型权重和计算）

### 安装步骤

1. **克隆仓库**：
   ```bash
   git clone https://github.com/RosettaCommons/foundry.git
   cd foundry
   ```

2. **安装依赖**：
   ```bash
   pip install -e .[all]
   ```

3. **下载模型权重**：
   ```bash
   foundry install rfd3 --checkpoint-dir <path/to/ckpt/dir>
   foundry install rf3 --checkpoint-dir <path/to/ckpt/dir>
   foundry install mpnn --checkpoint-dir <path/to/ckpt/dir>
   ```

4. **环境配置**：
   - 对于氢键计算，需要安装 HBPLUS 并设置 HBPLUS_PATH 环境变量
   - 对于大规模计算，建议配置适当的 CUDA 环境

## 快速开始

### 1. 设计蛋白质

```bash
rfd3 design out_dir=outputs/0 inputs=example_inputs/basic.json ckpt_path=<path/to/rfd3/checkpoint>
```

### 2. 预测结构

```bash
rf3 fold inputs=example_inputs/structure_prediction.json ckpt_path=<path/to/rf3/checkpoint>
```

### 3. 设计序列

```bash
mpnn design out_dir=outputs/mpnn inputs=example_inputs/sequence_design.json ckpt_path=<path/to/mpnn/checkpoint>
```

## 文档和资源

- **官方文档**：https://rosettacommons.github.io/foundry
- **GitHub 仓库**：https://github.com/RosettaCommons/foundry
- **示例输入**：foundry/models/rfd3/docs/demo.json
- **教程**：foundry/models/rfd3/docs/tutorials/

## 社区和支持

- **Slack 频道**：Rosetta Commons Slack  workspace
- **GitHub 讨论**：https://github.com/RosettaCommons/foundry/discussions
- **问题报告**：https://github.com/RosettaCommons/foundry/issues

## 许可证

RFD3 项目采用 MIT 许可证，详见 LICENSE 文件。

## 引用

如果您在研究中使用了 RFD3 项目，请引用相关论文：

- Watson, J.L., et al. "De novo design of protein structure and function with RFdiffusion." Nature (2023).
- Baek, M., et al. "Accurate prediction of protein structures and interactions using a three-track neural network." Science (2021).
- Dauparas, J., et al. "ProteinMPNN: A generative model for protein design." Science (2022).

## 技术依赖

Foundry 严格依赖于 AtomWorks 框架：
- **atomworks**：结构 I/O、预处理、特征化
- **foundry**：模型架构、训练、推理端点
- **models/<model>**：已发布的模型

## 安装方法

### 快速安装

```bash
pip install "rc-foundry[all]"
```

### Intel XPU 安装

对于 Intel XPU 设备，先安装带有 XPU 支持的 PyTorch，然后安装 Foundry：

```bash
pip install torch --index-url https://download.pytorch.org/whl/xpu
pip install "rc-foundry[all]"
```

### 下载模型权重

可以使用以下命令下载模型权重到目标文件夹：

```bash
foundry install base-models --checkpoint-dir <path/to/ckpt/dir>
```

其中 `checkpoint-dir` 默认会是 `~/.foundry/checkpoints`。Foundry 总是会在 `~/.foundry/checkpoints` 以及 `$FOUNDRY_CHECKPOINT_DIRS` 中搜索检查点。

### 列出可用的检查点

```bash
foundry list-available
```

### 检查已下载的检查点

```bash
foundry list-installed
```

## 模型文档

- **RFD3**：[详细文档](./foundry_rfd3.md)
- **RF3**：[详细文档](./foundry_rf3.md)
- **MPNN**：[详细文档](./foundry_mpnn.md)

## 开发指南

### 代码组织

- **严格依赖流**：`foundry` → `atomworks`

### 核心开发者（多包）

以可编辑模式安装 `foundry` 和模型以进行开发：

```bash
uv pip install -e '.[all,dev]'
```

### 添加新模型

要添加新模型：

1. 创建 `models/<model_name>/` 目录，包含自己的 `pyproject.toml`
2. 添加 `foundry` 作为依赖
3. 在 `models/<model_name>/src/` 中实现模型特定的代码
4. 用户可以使用以下命令安装：`uv pip install -e ./models/<model_name>`

## 预提交格式化

Foundry 提供了一个 `.pre-commit-config.yaml`，在每次提交前运行 `make format`（通过 `ruff format`）。在每个克隆中启用一次：

```bash
pip install pre-commit  # 如果尚未安装
pre-commit install
```

安装后，钩子会在每次 `git commit` 时自动格式化仓库。使用 `pre-commit run --all-files` 手动应用它。

## 引用

如果您在工作中使用此存储库的代码或数据，请引用相关工作：

- Corley et al., "Accelerating biomolecular modeling with atomworks and rf3", bioRxiv, 2025
- Butcher et al., "De novo Design of All-atom Biomolecular Interactions with RFdiffusion3", bioRxiv, 2025
- Dauparas et al., "Robust deep learning--based protein sequence design using ProteinMPNN", Science, 2022
- Dauparas et al., "Atomic context-conditioned protein sequence design using LigandMPNN", Nature Methods, 2025