# RFD3 使用智能代理（Trae 原生版）

## 目的
此脚本创建一个智能代理，利用 Trae 内置能力回答关于 RFD3 (RFdiffusion3) 的使用问题，无需部署额外模型。

## 工作流程

### 步骤 1：接收用户问题
```
用户问题：
<user_question>
```

### 步骤 2：搜索知识库
```
使用 Trae 命令搜索知识库：
search knowledge <user_question>
```

### 步骤 3：生成回答
```
基于搜索结果，生成对用户问题的详细回答：
<user_question>
<search_results>
```

### 步骤 4：处理后续追问
```
如果用户有后续追问，基于之前的对话生成回答：
<follow_up_question>
<previous_dialog>
</previous_dialog>
```

## 使用示例

### 示例 1：安装问题
```
用户问题：如何安装 RFD3？

使用 Trae 命令搜索知识库：
search knowledge 安装 RFD3

基于搜索结果，生成对用户问题的详细回答：
如何安装 RFD3？
[搜索结果中的相关内容]
```

### 示例 2：使用 RFD3 问题
```
用户问题：如何使用 RFD3 运行推理？

使用 Trae 命令搜索知识库：
search knowledge RFD3 运行推理

基于搜索结果，生成对用户问题的详细回答：
如何使用 RFD3 运行推理？
[搜索结果中的相关内容]
```

### 示例 3：参数问题
```
用户问题：RFD3 有哪些重要参数？

使用 Trae 命令搜索知识库：
search knowledge RFD3 参数

基于搜索结果，生成对用户问题的详细回答：
RFD3 有哪些重要参数？
[搜索结果中的相关内容]
```