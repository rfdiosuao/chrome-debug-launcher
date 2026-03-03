#!/usr/bin/env python3
"""
Chrome Debug 模式启动脚本
用 Playwright 启动带 CDP 端口的 Chromium，避免 crashpad 问题

用法：
    python chrome-debug-launcher.py     # 启动并保持运行
    python chrome-debug-launcher.py --port 9223  # 自定义端口
"""

import argparse
import time
import sys
from pathlib import Path

# 添加 Auto-Redbook-Skills 的虚拟环境
venv_path = Path(__file__).parent.parent / "Auto-Redbook-Skills" / ".venv"
if venv_path.exists():
    sys.path.insert(0, str(venv_path / "lib" / "python3.11" / "site-packages"))

from playwright.sync_api import sync_playwright


def launch_debug_browser(port=9222, headless=True):
    """启动带 CDP 端口的浏览器"""
    
    playwright = sync_playwright().start()
    
    browser = playwright.chromium.launch(
        headless=headless,
        args=[
            f'--remote-debugging-port={port}',
            '--remote-debugging-address=0.0.0.0',
            '--no-sandbox',
            '--disable-dev-shm-usage',
            '--disable-gpu',
        ]
    )
    
    print(f"✅ Chrome Debug 模式已启动")
    print(f"📡 CDP 端点：http://127.0.0.1:{port}")
    print(f"🔗 调试页面：http://127.0.0.1:{port}/json")
    print(f"📄 版本：{browser.version}")
    print(f"\n按 Ctrl+C 停止浏览器")
    
    # 保持运行
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("\n正在关闭浏览器...")
        browser.close()
        playwright.stop()
        print("已退出")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Chrome Debug 模式启动脚本")
    parser.add_argument("--port", type=int, default=9222, help="CDP 端口 (默认: 9222)")
    parser.add_argument("--no-headless", action="store_true", help="禁用 headless 模式")
    args = parser.parse_args()
    
    launch_debug_browser(port=args.port, headless=not args.no_headless)
