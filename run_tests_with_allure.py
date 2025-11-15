#!/usr/bin/env python3
"""
运行测试并生成 Allure 报告的脚本
支持 Windows、macOS 和 Linux 系统
"""

import os
import subprocess
import sys
import time
import platform
from pathlib import Path

from dotenv import load_dotenv


def get_venv_activation_command():
    """根据操作系统返回虚拟环境激活命令"""
    system = platform.system().lower()
    if system == "windows":
        return "venv\\Scripts\\activate"
    else:
        return "source venv/bin/activate"


def get_venv_path():
    """根据操作系统返回虚拟环境路径"""
    system = platform.system().lower()
    if system == "windows":
        return "venv"
    else:
        return "venv"


def run_command(command, description):
    """运行命令并显示结果"""
    print(f"\n{'='*60}")
    print(f"🚀 {description}")
    print(f"📝 执行命令: {command}")
    print(f"{'='*60}")

    try:
        # Windows 使用 cmd，其他系统使用 shell
        shell = True
        if platform.system().lower() == "windows":
            shell = True  # Windows 下使用 shell=True 来支持批处理命令
            
        result = subprocess.run(
            command, shell=shell, check=True, capture_output=True, text=True
        )
        print("✅ 命令执行成功")
        if result.stdout:
            print("📤 输出:")
            print(result.stdout)
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ 命令执行失败: {e}")
        if e.stdout:
            print("📤 标准输出:")
            print(e.stdout)
        if e.stderr:
            print("📤 错误输出:")
            print(e.stderr)
        return False


def main():
    """主函数"""
    print("🎯 AI面试系统自动化测试 - Allure 报告生成器")
    print("=" * 60)
    
    # 显示当前操作系统信息
    system = platform.system()
    print(f"🖥️  当前操作系统: {system}")
    
    # 加载 .env 配置
    load_dotenv(Path(__file__).resolve().parent / ".env")

    # 检查虚拟环境
    venv_path = get_venv_path()
    if not os.path.exists(venv_path):
        print("❌ 虚拟环境不存在，请先创建虚拟环境")
        if system.lower() == "windows":
            print("💡 运行: python -m venv venv")
        else:
            print("💡 运行: python3 -m venv venv")
        return False

    # 激活虚拟环境并安装依赖
    print("📦 检查并安装依赖...")
    
    # 获取激活命令
    activation_cmd = get_venv_activation_command()
    
    # 根据操作系统构建命令
    pytest_target = os.getenv("PYTEST_TARGET", "").strip()
    target_segment = f" {pytest_target}" if pytest_target else ""

    if system.lower() == "windows":
        # Windows 使用 && 连接命令
        install_command = f"{activation_cmd} && pip install allure-pytest"
        test_command = f"{activation_cmd} && pytest{target_segment} --alluredir=./allure-results -v"
    else:
        # Unix-like 系统使用 && 连接命令
        install_command = f"{activation_cmd} && pip install allure-pytest"
        test_command = f"{activation_cmd} && pytest{target_segment} --alluredir=./allure-results -v"

    # 安装 allure-pytest
    if not run_command(install_command, "安装 allure-pytest"):
        return False

    # 运行测试
    print("\n🧪 开始运行测试...")

    if not run_command(test_command, "运行测试用例"):
        print("⚠️ 测试运行完成（可能有失败的测试）")

    # 生成 Allure 报告
    print("\n📊 生成 Allure 报告...")

    # 检查 allure 命令是否可用
    if system.lower() == "windows":
        allure_check = subprocess.run(
            "where allure", shell=True, capture_output=True, text=True
        )
    else:
        allure_check = subprocess.run(
            "which allure", shell=True, capture_output=True, text=True
        )

    if allure_check.returncode == 0:
        # 使用系统安装的 allure
        allure_paths = [line.strip() for line in allure_check.stdout.splitlines() if line.strip()]
        if not allure_paths:
            print("❌ 未能解析 Allure 可执行文件路径")
            return False

        allure_path = allure_paths[0]
        if system.lower() == "windows":
            # 优先选择 .bat/.cmd，避免同时返回无扩展名和批处理文件导致的执行异常
            for candidate in allure_paths:
                if candidate.lower().endswith((".bat", ".cmd")):
                    allure_path = candidate
                    break

        print(f"✅ 找到 Allure: {allure_path}")

        safe_allure_path = f'"{allure_path}"'

        if not run_command(
            f"{safe_allure_path} generate ./allure-results -o ./allure-report --clean",
            "生成 HTML 报告",
        ):
            return False

        if not run_command(f"{safe_allure_path} open ./allure-report", "打开报告"):
            print("💡 报告已生成，可以手动打开: ./allure-report/index.html")
    else:
        # 使用 Python 包中的 allure
        print("🔍 系统未安装 Allure，使用 Python 包版本")
        
        # 构建跨平台的 allure 命令
        if system.lower() == "windows":
            allure_command = f"{activation_cmd} && python -m allure generate ./allure-results -o ./allure-report --clean"
        else:
            allure_command = f"{activation_cmd} && python -m allure generate ./allure-results -o ./allure-report --clean"

        if not run_command(allure_command, "生成 HTML 报告"):
            return False

        print("💡 报告已生成，可以手动打开: ./allure-report/index.html")

    print("\n🎉 测试和报告生成完成！")
    print("📁 报告位置: ./allure-report/index.html")
    print("📁 测试结果: ./allure-results/")

    return True


if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
