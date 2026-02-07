# RFD3 完整流程示例

本目录包含 RFD3 (RFdiffusion3) 从设计到生成序列再到验证的完整示例代码。

## 功能说明

`rfd3_complete_example.py` 脚本实现了以下功能：

1. **设计阶段**：
   - 准备输入结构
   - 定义设计区域（contig）
   - 设定位点（固定原子）

2. **序列生成阶段**：
   - 运行 RFD3 设计命令
   - 生成多个设计输出

3. **验证阶段**：
   - 收集设计结果
   - 使用 RF3 进行结构预测
   - 分析验证结果

## 依赖项

- Python 3.7+
- RFD3 (rfdiffusion3)
- RF3 (RosettaFold3)
- 可选：HBPLUS（用于氢键条件）

## 安装

1. 安装 RFD3 和 RF3：
   ```bash
   pip install rc-foundry[rfd3]
   ```

2. 下载模型权重：
   ```bash
   foundry install base-models --checkpoint-dir <path/to/ckpt/dir>
   ```

## 使用方法

### 基本用法

```bash
python rfd3_complete_example.py \
    --input-pdb <path/to/input.pdb> \
    --design-regions "A1-50,30,A60-100" \
    --num-outputs 10
```

### 设定位点

```bash
python rfd3_complete_example.py \
    --input-pdb <path/to/input.pdb> \
    --design-regions "A1-50,30,A60-100" \
    --fixed-sites '{"A20": "CA,C,B", "A30": "CA,C,B"}' \
    --num-outputs 10
```

### 参数说明

- `--input-pdb`：输入 PDB 文件路径（必需）
- `--design-regions`：设计区域 contig 字符串（必需）
- `--fixed-sites`：固定位点 JSON 字符串（可选）
- `--num-outputs`：设计输出数量（默认：10）
- `--out-dir`：输出目录（默认：自动生成）

## 示例

### 示例 1：基本设计

```bash
python rfd3_complete_example.py \
    --input-pdb models/rfd3/docs/demo/input.pdb \
    --design-regions "A1-40,30,A50-80" \
    --num-outputs 5
```

### 示例 2：带固定位点的设计

```bash
python rfd3_complete_example.py \
    --input-pdb models/rfd3/docs/demo/input.pdb \
    --design-regions "A1-40,30,A50-80" \
    --fixed-sites '{"A20": "CA,C,B", "A30": "CA,C,B", "A60": "CA,C,B"}' \
    --num-outputs 5
```

## 输出结构

运行后，输出目录将包含以下内容：

```
logs/rfd3_complete_workflow_<timestamp>/
├── design_input.json        # 设计输入文件
├── validation_input.json    # 验证输入文件
├── design/                  # 设计输出目录
│   ├── design_job_0/        # 设计任务输出
│   │   ├── 000000.pdb       # 设计结果 1
│   │   ├── 000001.pdb       # 设计结果 2
│   │   └── ...
└── validation/              # 验证输出目录
    ├── design_1/            # 第一个设计的验证
    ├── design_2/            # 第二个设计的验证
    └── ...
```

## 注意事项

1. 确保输入的 PDB 文件格式正确
2. 设计区域 contig 字符串需要正确格式化
3. 固定位点的原子名称需要与 PDB 文件中的一致
4. 运行时间取决于设计复杂度和输出数量

## 故障排除

- **设计失败**：检查输入 PDB 文件和 contig 字符串格式
- **验证失败**：确保 RF3 模型权重已正确下载
- **依赖项错误**：确保所有依赖项已正确安装

## 参考资料

- [RFD3 官方文档](https://github.com/RosettaCommons/RFdiffusion)
- [RF3 官方文档](https://github.com/RosettaCommons/RosettaFold)
