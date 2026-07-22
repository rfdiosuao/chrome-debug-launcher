<p align="center"><a href="README.md">简体中文</a> · <strong>English</strong></p>

# 🚀 Chrome Debug Launcher

A small Playwright-based launcher for starting Chromium with a remote debugging port while avoiding the `chrome_crashpad_handler: --database is required` failure seen in newer Chromium builds.

## Background

Launching Chromium directly can fail because Chromium 145+ requires a Crashpad database argument that is not always propagated by a raw command-line launch. Playwright configures the child processes correctly.

## Installation

```bash
pip install playwright
playwright install chromium
```

## Usage

```bash
# Default port: 9222
python chrome-debug-launcher.py

# Custom port
python chrome-debug-launcher.py --port 9223

# Visible browser window
python chrome-debug-launcher.py --no-headless
```

Verify the endpoint:

```bash
curl http://127.0.0.1:9222/json/version
```

## CDP Endpoints

- `http://127.0.0.1:9222/json/version` — browser and protocol information
- `http://127.0.0.1:9222/json` — open pages and WebSocket endpoints
- `http://127.0.0.1:9222/json/<pageId>` — page-specific target data

## Environment

- Python 3.11+
- Playwright 1.58+
- Chromium 145+ for the original Crashpad issue

The launcher exposes a debugging endpoint. Bind it only to trusted interfaces and never expose it to an untrusted network without access controls.

## References

- [Chrome DevTools Protocol](https://chromedevtools.github.io/devtools-protocol/)
- [Playwright for Python](https://playwright.dev/python/)
