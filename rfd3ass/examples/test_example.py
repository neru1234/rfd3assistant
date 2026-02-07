#!/usr/bin/env python3
"""
测试 RFD3 完整流程示例代码

本脚本用于验证示例代码的语法和基本功能，而不需要实际运行完整的工作流。
"""

import os
import sys
import json

# 添加当前目录到 Python 路径
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

try:
    # 导入示例代码
    from rfd3_complete_example import RFD3CompleteWorkflow
    print("✅ 成功导入 RFD3CompleteWorkflow 类")
except ImportError as e:
    print(f"❌ 导入失败: {e}")
    sys.exit(1)

def test_workflow_initialization():
    """测试工作流初始化"""
    print("\n测试 1: 工作流初始化")
    try:
        workflow = RFD3CompleteWorkflow(out_dir="test_output")
        print("✅ 成功初始化工作流")
        print(f"✅ 输出目录: {workflow.out_dir}")
        return True
    except Exception as e:
        print(f"❌ 初始化失败: {e}")
        return False

def test_input_preparation():
    """测试输入准备"""
    print("\n测试 2: 输入准备")
    try:
        workflow = RFD3CompleteWorkflow(out_dir="test_output")
        
        # 创建一个假的 PDB 文件路径
        fake_pdb = "test.pdb"
        
        # 测试设计区域
        design_regions = "A1-50,30,A60-100"
        
        # 测试固定位点
        fixed_sites = {
            "A20": "CA,C,B",
            "A30": "CA,C,B"
        }
        
        input_file = workflow.prepare_design_input(fake_pdb, design_regions, fixed_sites)
        print(f"✅ 成功创建输入文件: {input_file}")
        
        # 验证输入文件内容
        with open(input_file, 'r') as f:
            input_data = json.load(f)
        
        print("✅ 输入文件内容验证:")
        print(f"  - 输入 PDB: {input_data['design_job']['input']}")
        print(f"  - 设计区域: {input_data['design_job']['contig']}")
        print(f"  - 固定位点: {input_data['design_job'].get('select_fixed_atoms', '无')}")
        
        return True
    except Exception as e:
        print(f"❌ 输入准备失败: {e}")
        return False

def test_validation_preparation():
    """测试验证输入准备"""
    print("\n测试 3: 验证输入准备")
    try:
        workflow = RFD3CompleteWorkflow(out_dir="test_output")
        
        # 测试设计结果
        design_results = ["design_1.pdb", "design_2.pdb"]
        
        validation_input = workflow.prepare_validation_input(design_results)
        print(f"✅ 成功创建验证输入文件: {validation_input}")
        
        # 验证输入文件内容
        with open(validation_input, 'r') as f:
            input_data = json.load(f)
        
        print("✅ 验证输入文件内容验证:")
        print(f"  - 验证任务数量: {len(input_data)}")
        for i, task in enumerate(input_data):
            print(f"  - 任务 {i+1}: {task['name']}")
            print(f"    - 组件: {task['components'][0]['path']}")
        
        return True
    except Exception as e:
        print(f"❌ 验证输入准备失败: {e}")
        return False

def test_cleanup():
    """测试清理"""
    print("\n测试 4: 清理")
    try:
        # 清理测试输出目录
        import shutil
        if os.path.exists("test_output"):
            shutil.rmtree("test_output")
            print("✅ 成功清理测试输出目录")
        else:
            print("✅ 测试输出目录不存在，无需清理")
        return True
    except Exception as e:
        print(f"❌ 清理失败: {e}")
        return False

def main():
    """主测试函数"""
    print("开始测试 RFD3 完整流程示例代码")
    print("=" * 60)
    
    tests = [
        test_workflow_initialization,
        test_input_preparation,
        test_validation_preparation,
        test_cleanup
    ]
    
    passed = 0
    total = len(tests)
    
    for test in tests:
        if test():
            passed += 1
    
    print("\n" + "=" * 60)
    print(f"测试结果: {passed}/{total} 通过")
    
    if passed == total:
        print("🎉 所有测试通过！")
        print("\n示例代码语法正确，可以正常使用。")
        print("\n使用方法:")
        print("python rfd3_complete_example.py \\")
        print("    --input-pdb <path/to/input.pdb> \\")
        print("    --design-regions \"A1-50,30,A60-100\" \\")
        print("    --fixed-sites '{\"A20\": \"CA,C,B\", \"A30\": \"CA,C,B\"}' \\")
        print("    --num-outputs 10")
        return 0
    else:
        print("❌ 部分测试失败，请检查代码。")
        return 1

if __name__ == "__main__":
    sys.exit(main())
