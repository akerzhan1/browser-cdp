# Browser CDP Skill

Chrome DevTools Protocol (CDP) 浏览器自动化控制

## Description

通过Chrome远程调试协议直接控制浏览器，无需启动新实例，效率更高、响应更快。

## Prerequisites

1. Chrome浏览器已安装
2. Chrome已启动远程调试模式：
   ```bash
   chrome.exe --remote-debugging-port=9222 --remote-allow-origins=*
   ```

## Usage

### Python API

```python
from browser_cdp import BrowserCDP

browser = BrowserCDP("http://localhost:9222")
browser.connect_page()

# 导航
browser.navigate("https://example.com")

# 点击元素
browser.click_element("#submit-button")

# 输入文本
browser.type_text("#search-input", "search term")

# 获取内容
content = browser.get_content()

# 截图
browser.screenshot("screenshot.png")

# 关闭
browser.close()
```

### CLI

```bash
# 导航到URL
python -m browser_cdp navigate <url>

# 截图
python -m browser_cdp screenshot <url> <output.png>

# 获取页面内容
python -m browser_cdp content <url>
```

## Features

- ✅ 直接CDP协议通信
- ✅ 复用浏览器实例
- ✅ 毫秒级响应
- ✅ 支持导航、点击、输入、截图
- ✅ 支持JavaScript执行

## Configuration

环境变量：
- `CHROME_CDP_URL`: Chrome调试地址，默认 `http://localhost:9222`

## Files

- `browser_cdp.py` - 核心模块
- `cli.py` - 命令行接口

## Author

彦祖
