---
title: MPNN (ProteinMPNN/LigandMPNN) 使用指南
author: txtpower community
created: 2024-01-01
updated: 2024-01-02
tags:
  - foundry
  - mpnn
  - protein-design
  - usage
---

# MPNN (ProteinMPNN/LigandMPNN) 使用指南

ProteinMPNN 能够在给定蛋白质固定骨架结构的情况下设计蛋白质序列。LigandMPNN 扩展了此功能，能够在配体（即小分子、离子、DNA/RNA 等）的情况下进行固定骨架序列设计。本指南将详细介绍 MPNN 的使用方法和参数。

## 安装方法

### 安装所有模型（推荐）

请参考 [RFD3 项目概述](./rfd3_overview.md) 中的安装说明。

### 仅安装 MPNN

```bash
uv pip install -e ".[mpnn]"
```

## 下载模型权重

### ProteinMPNN 权重

使用以下设置与这些 ProteinMPNN 权重：
- `model_type`: `"protein_mpnn"`
- `is_legacy_weights`: `True`

#### 48 最近邻，训练期间 σ = 0.20 Å 高斯噪声：

```bash
wget https://files.ipd.uw.edu/pub/ligandmpnn/proteinmpnn_v_48_020.pt
```

#### 其他 ProteinMPNN 权重

- 48 最近邻，训练期间 σ = 0.02 Å 高斯噪声：
  ```bash
  wget https://files.ipd.uw.edu/pub/ligandmpnn/proteinmpnn_v_48_002.pt
  ```

- 48 最近邻，训练期间 σ = 0.10 Å 高斯噪声：
  ```bash
  wget https://files.ipd.uw.edu/pub/ligandmpnn/proteinmpnn_v_48_010.pt
  ```

- 48 最近邻，训练期间 σ = 0.30 Å 高斯噪声：
  ```bash
  wget https://files.ipd.uw.edu/pub/ligandmpnn/proteinmpnn_v_48_030.pt
  ```

### LigandMPNN 权重

使用以下设置与这些 LigandMPNN 权重：
- `model_type`: `"ligand_mpnn"`
- `is_legacy_weights`: `True`

#### 32 最近邻，训练期间 σ = 0.10 Å 高斯噪声，25 配体原子上下文：

```bash
wget https://files.ipd.uw.edu/pub/ligandmpnn/ligandmpnn_v_32_010_25.pt
```

#### 其他 LigandMPNN 权重

- 32 最近邻，训练期间 σ = 0.05 Å 高斯噪声，25 配体原子上下文：
  ```bash
  wget https://files.ipd.uw.edu/pub/ligandmpnn/ligandmpnn_v_32_005_25.pt
  ```

- 32 最近邻，训练期间 σ = 0.20 Å 高斯噪声，25 配体原子上下文：
  ```bash
  wget https://files.ipd.uw.edu/pub/ligandmpnn/ligandmpnn_v_32_020_25.pt
  ```

- 32 最近邻，训练期间 σ = 0.30 Å 高斯噪声，25 配体原子上下文：
  ```bash
  wget https://files.ipd.uw.edu/pub/ligandmpnn/ligandmpnn_v_32_030_25.pt
  ```

### SolubleMPNN 权重

使用以下设置与这些 SolubleMPNN 权重：
- `model_type`: `"protein_mpnn"`
- `is_legacy_weights`: `True`

#### 48 最近邻，训练期间 σ = 0.20 Å 高斯噪声：

```bash
wget https://files.ipd.uw.edu/pub/ligandmpnn/solublempnn_v_48_020.pt
```

#### 其他 SolubleMPNN 权重

- 48 最近邻，训练期间 σ = 0.02 Å 高斯噪声：
  ```bash
  wget https://files.ipd.uw.edu/pub/ligandmpnn/solublempnn_v_48_002.pt
  ```

- 48 最近邻，训练期间 σ = 0.10 Å 高斯噪声：
  ```bash
  wget https://files.ipd.uw.edu/pub/ligandmpnn/solublempnn_v_48_010.pt
  ```

- 48 最近邻，训练期间 σ = 0.30 Å 高斯噪声：
  ```bash
  wget https://files.ipd.uw.edu/pub/ligandmpnn/solublempnn_v_48_030.pt
  ```

## 运行推理

### 命令行推理

详细文档即将推出！

### 基于 JSON 的推理

详细文档即将推出！

### 程序化（脚本化）推理

详细文档即将推出！

## 注意事项

### 已知问题

- 当前存在从 CIF/原子数组注释加载 MPNN 用户注释（温度、设计残基等）的问题。命令行传递这些选项按预期工作，通过 MPNNInferenceEngine 的 `input_dict` 规范也是如此。

### 重要说明

- 由于形状限制，`mpnn_bias` 和 `mpnn_pair_bias` 注释目前无法保存到 CIF 文件中。因此，当从 CIF 文件重新加载设计的结构时，必须重新创建这些注释（要么直接在原子数组上进行注释，要么通过输入配置字典）。

## 训练

ProteinMPNN/LigandMPNN/SolubleMPNN 模型的训练说明将很快在此更新。

### 重要说明

- **训练代码和新权重**：我们正在努力发布用于重新训练 ProteinMPNN、LigandMPNN 和 SolubleMPNN 重新实现的数据框。此外，我们正在完成重新训练运行，并将很快发布在此存储库中重新训练的权重。