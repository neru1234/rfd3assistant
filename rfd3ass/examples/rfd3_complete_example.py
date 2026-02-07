#!/usr/bin/env python3
"""
RFD3 完整流程示例：从设计到生成序列再到验证

本示例展示了如何使用 RFD3 进行蛋白质设计，包括：
1. 设计阶段：准备输入结构、定义设计区域、设定位点
2. 序列生成阶段：运行 RFD3 设计命令
3. 验证阶段：使用 RF3 进行结构预测和评估
"""

import os
import json
import subprocess
import argparse
from datetime import datetime

class RFD3CompleteWorkflow:
    def __init__(self, out_dir=None):
        """初始化工作流"""
        if out_dir is None:
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            self.out_dir = f"logs/rfd3_complete_workflow_{timestamp}"
        else:
            self.out_dir = out_dir
        
        self.design_out_dir = os.path.join(self.out_dir, "design")
        self.validation_out_dir = os.path.join(self.out_dir, "validation")
        
        # 创建输出目录
        for directory in [self.out_dir, self.design_out_dir, self.validation_out_dir]:
            os.makedirs(directory, exist_ok=True)
        
        print(f"工作流输出目录: {self.out_dir}")
    
    def prepare_design_input(self, input_pdb, design_regions, fixed_sites=None):
        """准备设计输入文件"""
        input_config = {
            "design_job": {
                "input": input_pdb,
                "contig": design_regions,
                "length": "100-120",  # 总设计长度约束
                "select_unfixed_sequence": True  # 允许序列更改
            }
        }
        
        # 添加固定位点
        if fixed_sites:
            input_config["design_job"]["select_fixed_atoms"] = fixed_sites
        
        input_file = os.path.join(self.out_dir, "design_input.json")
        with open(input_file, 'w') as f:
            json.dump(input_config, f, indent=2)
        
        print(f"设计输入文件已创建: {input_file}")
        return input_file
    
    def run_design(self, input_file, num_outputs=10):
        """运行 RFD3 设计"""
        cmd = [
            "rfd3", "design",
            f"out_dir={self.design_out_dir}",
            f"inputs={input_file}",
            "skip_existing=False",
            "dump_trajectories=True",
            "prevalidate_inputs=True",
            f"num_outputs={num_outputs}"
        ]
        
        print(f"运行设计命令: {' '.join(cmd)}")
        
        try:
            result = subprocess.run(cmd, capture_output=True, text=True, check=True)
            print("设计完成!")
            print("标准输出:")
            print(result.stdout[:500] + "..." if len(result.stdout) > 500 else result.stdout)
            return True
        except subprocess.CalledProcessError as e:
            print(f"设计失败: {e}")
            print("错误输出:")
            print(e.stderr)
            return False
    
    def collect_design_results(self):
        """收集设计结果"""
        design_results = []
        
        # 查找设计输出文件
        for root, dirs, files in os.walk(self.design_out_dir):
            for file in files:
                if file.endswith(".pdb") or file.endswith(".cif"):
                    design_results.append(os.path.join(root, file))
        
        print(f"找到 {len(design_results)} 个设计结果")
        for result in design_results[:5]:  # 只显示前5个
            print(f"- {result}")
        
        if len(design_results) > 5:
            print(f"... 还有 {len(design_results) - 5} 个结果")
        
        return design_results
    
    def prepare_validation_input(self, design_results):
        """准备验证输入文件"""
        validation_inputs = []
        
        for i, result_file in enumerate(design_results[:5]):  # 只验证前5个结果
            validation_inputs.append({
                "name": f"design_{i+1}",
                "components": [
                    {
                        "path": result_file
                    }
                ]
            })
        
        input_file = os.path.join(self.out_dir, "validation_input.json")
        with open(input_file, 'w') as f:
            json.dump(validation_inputs, f, indent=2)
        
        print(f"验证输入文件已创建: {input_file}")
        return input_file
    
    def run_validation(self, input_file):
        """运行 RF3 验证"""
        cmd = [
            "rf3", "fold",
            f"inputs={input_file}",
            f"out_dir={self.validation_out_dir}",
            "skip_existing=False"
        ]
        
        print(f"运行验证命令: {' '.join(cmd)}")
        
        try:
            result = subprocess.run(cmd, capture_output=True, text=True, check=True)
            print("验证完成!")
            print("标准输出:")
            print(result.stdout[:500] + "..." if len(result.stdout) > 500 else result.stdout)
            return True
        except subprocess.CalledProcessError as e:
            print(f"验证失败: {e}")
            print("错误输出:")
            print(e.stderr)
            return False
    
    def analyze_results(self):
        """分析结果"""
        print("\n=== 结果分析 ===")
        print(f"设计输出目录: {self.design_out_dir}")
        print(f"验证输出目录: {self.validation_out_dir}")
        
        # 检查设计结果
        design_results = self.collect_design_results()
        
        # 检查验证结果
        validation_results = []
        for root, dirs, files in os.walk(self.validation_out_dir):
            for file in files:
                if file.endswith(".pdb") or file.endswith(".cif"):
                    validation_results.append(os.path.join(root, file))
        
        print(f"\n验证结果数量: {len(validation_results)}")
        for result in validation_results[:5]:
            print(f"- {result}")
        
        if len(validation_results) > 5:
            print(f"... 还有 {len(validation_results) - 5} 个验证结果")
    
    def run_complete_workflow(self, input_pdb, design_regions, fixed_sites=None, num_outputs=10):
        """运行完整工作流"""
        print("\n=== RFD3 完整工作流开始 ===")
        
        # 1. 准备设计输入
        print("\n1. 准备设计输入...")
        design_input = self.prepare_design_input(input_pdb, design_regions, fixed_sites)
        
        # 2. 运行设计
        print("\n2. 运行 RFD3 设计...")
        design_success = self.run_design(design_input, num_outputs)
        
        if not design_success:
            print("设计失败，工作流终止")
            return False
        
        # 3. 收集设计结果
        print("\n3. 收集设计结果...")
        design_results = self.collect_design_results()
        
        if not design_results:
            print("未找到设计结果，工作流终止")
            return False
        
        # 4. 准备验证输入
        print("\n4. 准备验证输入...")
        validation_input = self.prepare_validation_input(design_results)
        
        # 5. 运行验证
        print("\n5. 运行 RF3 验证...")
        validation_success = self.run_validation(validation_input)
        
        if not validation_success:
            print("验证失败")
        
        # 6. 分析结果
        print("\n6. 分析结果...")
        self.analyze_results()
        
        print("\n=== RFD3 完整工作流完成 ===")
        return True

def main():
    """主函数"""
    parser = argparse.ArgumentParser(description="RFD3 完整工作流示例")
    parser.add_argument("--input-pdb", required=True, help="输入 PDB 文件路径")
    parser.add_argument("--design-regions", required=True, help="设计区域 contig 字符串，例如: A1-50,30,A60-100")
    parser.add_argument("--fixed-sites", help="固定位点 JSON 字符串，例如: '{\"A20\": \"CA,C,B\", \"A30\": \"CA,C,B\"}'")
    parser.add_argument("--num-outputs", type=int, default=10, help="设计输出数量")
    parser.add_argument("--out-dir", help="输出目录")
    
    args = parser.parse_args()
    
    # 解析固定位点
    fixed_sites = None
    if args.fixed_sites:
        try:
            fixed_sites = json.loads(args.fixed_sites)
            print(f"固定位点: {fixed_sites}")
        except json.JSONDecodeError as e:
            print(f"固定位点 JSON 解析错误: {e}")
            return
    
    # 创建并运行工作流
    workflow = RFD3CompleteWorkflow(out_dir=args.out_dir)
    workflow.run_complete_workflow(
        input_pdb=args.input_pdb,
        design_regions=args.design_regions,
        fixed_sites=fixed_sites,
        num_outputs=args.num_outputs
    )

if __name__ == "__main__":
    main()
