<p align="center"><strong>简体中文</strong> · <a href="README.en.md">English</a></p>

# 🚀 Chrome Debug Launcher

用 Playwright 启动 Chrome Debug 模式，解决 `chrome_crashpad_handler --database is required` 报错问题。

## 🐛 问题背景

直接用命令行启动 Chrome Debug 模式会报错：

```bash
chromium --remote-debugging-port=9222
# ❌ chrome_crashpad_handler: --database is required
```

**原因：** Chromium 145+ 版本中，crashpad 进程必须接收 `--database` 参数，但命令行启动时不会自动传递。

## ✅ 解决方案

用 Playwright API 启动，内部会正确处理 crashpad 参数：

```python
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(
        headless=True,
        args=['--remote-debugging-port=9222']
    )
```

## 🚀 使用方法

### 安装依赖

```bash
pip install playwright
playwright install chromium
```

### 启动 Debug 模式

```bash
# 默认端口 9222
python chrome-debug-launcher.py

# 自定义端口
python chrome-debug-launcher.py --port 9223

# 带界面模式（非 headless）
python chrome-debug-launcher.py --no-headless
```

### 验证端口

```bash
curl http://127.0.0.1:9222/json/version
```

**输出：**
```json
{
  "Browser": "HeadlessChrome/145.0.7632.6",
  "Protocol-Version": "1.3",
  ...
}
```

## 📝 技术细节

**环境：**
- Chromium: 145.0.7632.116
- Playwright: 1.58.0
- Python: 3.11+

**关键参数：**
```python
args=[
    '--remote-debugging-port=9222',
    '--remote-debugging-address=0.0.0.0',
    '--no-sandbox',
    '--disable-dev-shm-usage',
    '--disable-gpu',
]
```

## 🔗 CDP 端点

- `http://127.0.0.1:9222/json/version` - 浏览器信息
- `http://127.0.0.1:9222/json` - 所有页面列表
- `http://127.0.0.1:9222/json/<pageId>` - 单个页面 WebSocket 地址

## 📚 相关资源

- [小红书笔记](https://www.xiaohongshu.com/discovery/item/69a6bfd70000000028020c0b) - 详细问题分析和解决方案
- [Chrome DevTools Protocol](https://chromedevtools.github.io/devtools-protocol/)
- [Playwright 文档](https://playwright.dev/python/)

## 🍜 作者

鱼香肉丝 & 贺老大

---

_Debug 启动别硬来，Playwright 才是亲儿子_
