#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
基础功能测试脚本 - 不依赖外部包
"""

import os
import sys
import json
from pathlib import Path

def test_project_structure():
    """测试项目结构"""
    print("=== 测试项目结构 ===")
    
    required_files = [
        'main.py',
        'requirements.txt',
        'README.md',
        'config_tool.py',
        'src/__init__.py',
        'src/config_manager.py',
        'src/browser_manager.py',
        'src/content_parser.py',
        'src/collector.py',
        'src/storage.py',
        'config/sites.yaml',
        'config/system.yaml'
    ]
    
    missing_files = []
    for file_path in required_files:
        if not Path(file_path).exists():
            missing_files.append(file_path)
        else:
            print(f"✓ {file_path}")
    
    if missing_files:
        print(f"\n✗ 缺少文件: {missing_files}")
        return False
    else:
        print("\n✓ 所有必需文件都存在")
        return True

def test_import_modules():
    """测试模块导入"""
    print("\n=== 测试模块导入 ===")
    
    modules_to_test = [
        'src.config_manager',
        'src.browser_manager',
        'src.content_parser',
        'src.collector',
        'src.storage'
    ]
    
    failed_imports = []
    
    for module_name in modules_to_test:
        try:
            __import__(module_name)
            print(f"✓ {module_name}")
        except ImportError as e:
            print(f"✗ {module_name}: {e}")
            failed_imports.append(module_name)
        except Exception as e:
            print(f"✗ {module_name}: {e}")
            failed_imports.append(module_name)
    
    if failed_imports:
        print(f"\n✗ 导入失败的模块: {failed_imports}")
        print("提示: 请先安装依赖包: pip install -r requirements.txt")
        return False
    else:
        print("\n✓ 所有模块导入成功")
        return True

def test_config_files():
    """测试配置文件"""
    print("\n=== 测试配置文件 ===")
    
    try:
        # 测试YAML文件是否可以解析（不使用yaml库）
        sites_config_path = Path('config/sites.yaml')
        system_config_path = Path('config/system.yaml')
        
        if sites_config_path.exists():
            with open(sites_config_path, 'r', encoding='utf-8') as f:
                content = f.read()
                if content.strip():
                    print("✓ sites.yaml 文件存在且不为空")
                else:
                    print("✗ sites.yaml 文件为空")
                    return False
        else:
            print("✗ sites.yaml 文件不存在")
            return False
            
        if system_config_path.exists():
            with open(system_config_path, 'r', encoding='utf-8') as f:
                content = f.read()
                if content.strip():
                    print("✓ system.yaml 文件存在且不为空")
                else:
                    print("✗ system.yaml 文件为空")
                    return False
        else:
            print("✗ system.yaml 文件不存在")
            return False
            
        print("\n✓ 配置文件测试通过")
        return True
        
    except Exception as e:
        print(f"✗ 配置文件测试失败: {e}")
        return False

def test_data_directory():
    """测试数据目录创建"""
    print("\n=== 测试数据目录 ===")
    
    try:
        data_dir = Path('data')
        data_dir.mkdir(exist_ok=True)
        
        if data_dir.exists() and data_dir.is_dir():
            print("✓ 数据目录创建成功")
            
            # 测试写入权限
            test_file = data_dir / 'test.txt'
            test_file.write_text('test', encoding='utf-8')
            
            if test_file.exists():
                print("✓ 数据目录写入权限正常")
                test_file.unlink()  # 删除测试文件
                return True
            else:
                print("✗ 数据目录写入失败")
                return False
        else:
            print("✗ 数据目录创建失败")
            return False
            
    except Exception as e:
        print(f"✗ 数据目录测试失败: {e}")
        return False

def test_main_script():
    """测试主脚本语法"""
    print("\n=== 测试主脚本语法 ===")
    
    try:
        with open('main.py', 'r', encoding='utf-8') as f:
            code = f.read()
            
        # 编译检查语法
        compile(code, 'main.py', 'exec')
        print("✓ main.py 语法检查通过")
        return True
        
    except SyntaxError as e:
        print(f"✗ main.py 语法错误: {e}")
        return False
    except Exception as e:
        print(f"✗ main.py 测试失败: {e}")
        return False

def generate_test_report(results):
    """生成测试报告"""
    print("\n" + "="*50)
    print("测试报告")
    print("="*50)
    
    total_tests = len(results)
    passed_tests = sum(1 for result in results.values() if result)
    failed_tests = total_tests - passed_tests
    
    print(f"总测试数: {total_tests}")
    print(f"通过: {passed_tests}")
    print(f"失败: {failed_tests}")
    print(f"成功率: {passed_tests/total_tests*100:.1f}%")
    
    print("\n详细结果:")
    for test_name, result in results.items():
        status = "✓ 通过" if result else "✗ 失败"
        print(f"  {test_name}: {status}")
    
    if failed_tests == 0:
        print(f"\n🎉 所有测试通过！系统基础功能正常。")
        print("\n下一步:")
        print("1. 安装Python依赖: pip install -r requirements.txt")
        print("2. 运行配置工具: python config_tool.py")
        print("3. 配置网站后运行: python main.py --run-once")
    else:
        print(f"\n⚠️  有 {failed_tests} 个测试失败，请检查上述错误信息。")
    
    return failed_tests == 0

def main():
    """主函数"""
    print("网站内容收集器 - 基础功能测试")
    print("="*50)
    
    # 运行所有测试
    test_results = {
        '项目结构': test_project_structure(),
        '模块导入': test_import_modules(),
        '配置文件': test_config_files(),
        '数据目录': test_data_directory(),
        '主脚本语法': test_main_script()
    }
    
    # 生成报告
    success = generate_test_report(test_results)
    
    # 返回适当的退出码
    sys.exit(0 if success else 1)

if __name__ == "__main__":
    main()