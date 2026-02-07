# Foundry 项目使用指南脚本

## 目的
这个脚本帮助用户快速了解和使用 Foundry 项目，包括其主要模型 RFD3、RF3 和 MPNN 的使用方法和参数。

## 如何使用
1. 提供您想了解的 Foundry 相关主题
2. 脚本将提供相关的文档和使用指南
3. 按照指南进行操作

## 工作流程

### 步骤 1: 选择主题
```
选择您想了解的 Foundry 相关主题:
<topic>
```

### 步骤 2: 获取相关文档
```
获取关于 <topic> 的文档:
<topic>
```

### 步骤 3: 执行操作
```
按照文档中的指南执行操作:
<guide>
```

### 步骤 4: 解决问题
```
如果遇到问题，请参考以下解决方案:
<problem>
```

## 可用主题

### 1. Foundry 项目概述
- 项目简介
- 核心功能
- 技术依赖
- 安装方法
- 下载模型权重

### 2. RFD3 (RFdiffusion3)
- 安装方法
- 运行推理
- 命令行参数
- 输入规范字段
- InputSelection 迷你语言
- Contig 字符串
- 示例 JSON 配置
- 训练和微调

### 3. RF3 (RosettaFold3)
- 安装方法
- 下载模型权重
- 运行推理
- 输出文件
- 常见场景
- 命令行参数
- 查看预测结构

### 4. MPNN (ProteinMPNN/LigandMPNN)
- 安装方法
- 下载模型权重
- 运行推理
- 注意事项

## 示例

### 示例 1: 安装 Foundry
```
选择您想了解的 Foundry 相关主题:
安装 Foundry

获取关于 安装 Foundry 的文档:
安装 Foundry

按照文档中的指南执行操作:
1. 运行命令: pip install "rc-foundry[all]"
2. 下载模型权重: foundry install base-models --checkpoint-dir <path/to/ckpt/dir>
```

### 示例 2: 使用 RFD3 运行推理
```
选择您想了解的 Foundry 相关主题:
使用 RFD3 运行推理

获取关于 使用 RFD3 运行推理 的文档:
使用 RFD3 运行推理

按照文档中的指南执行操作:
1. 准备 JSON 输入文件
2. 运行命令: rfd3 design out_dir=<path/to/outdir> inputs=<path/to/inputs>
```

### 示例 3: 使用 RF3 折叠蛋白质
```
选择您想了解的 Foundry 相关主题:
使用 RF3 折叠蛋白质

获取关于 使用 RF3 折叠蛋白质 的文档:
使用 RF3 折叠蛋白质

按照文档中的指南执行操作:
1. 准备 JSON 输入文件
2. 运行命令: rf3 fold inputs='<path/to/input.json>'
```

## 常见问题

### 问题 1: 模型权重下载失败
**解决方案:**
- 检查网络连接
- 确保使用正确的下载链接
- 尝试使用 wget 或 curl 命令下载

### 问题 2: 推理运行失败
**解决方案:**
- 检查输入文件格式是否正确
- 确保模型权重已正确下载
- 检查 GPU 内存是否足够
- 查看错误信息并参考相关文档

### 问题 3: 输出文件格式问题
**解决方案:**
- 使用 PyMol 或其他支持 CIF 格式的工具查看结构
- 对于压缩文件 (.gz)，可以直接使用 PyMol 打开
- 对于 CSV 和 score 文件，可以使用文本编辑器或电子表格软件查看

## 参考文档

- [Foundry 项目概述](../knowledge/foundry_overview.md)
- [RFD3 使用指南](../knowledge/foundry_rfd3.md)
- [RF3 使用指南](../knowledge/foundry_rf3.md)
- [MPNN 使用指南](../knowledge/foundry_mpnn.md)