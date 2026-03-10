#!/usr/bin/env python3
"""
Browser CDP CLI - 浏览器自动化命令行工具
"""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from browser_cdp import BrowserCDP

def main():
    if len(sys.argv) < 2:
        print("Usage: python -m browser_cdp <command> [args]")
        print("Commands:")
        print("  navigate <url>       - 导航到URL")
        print("  screenshot <url> <file> - 截图保存")
        print("  content <url>        - 获取页面HTML")
        print("  click <url> <selector> - 点击元素")
        print("  type <url> <selector> <text> - 输入文本")
        sys.exit(1)
    
    cmd = sys.argv[1]
    cdp_url = os.environ.get("CHROME_CDP_URL", "http://localhost:9222")
    
    browser = BrowserCDP(cdp_url)
    
    try:
        if not browser.connect_page():
            print("错误: 无法连接到Chrome，请确保已启动远程调试")
            print("启动命令: chrome.exe --remote-debugging-port=9222 --remote-allow-origins=*")
            sys.exit(1)
        
        if cmd == "navigate":
            url = sys.argv[2]
            browser.navigate(url)
            print(f"已导航到: {url}")
            
        elif cmd == "screenshot":
            url = sys.argv[2]
            output = sys.argv[3]
            browser.navigate(url)
            browser.screenshot(output)
            print(f"截图已保存: {output}")
            
        elif cmd == "content":
            url = sys.argv[2]
            browser.navigate(url)
            content = browser.get_content()
            print(content[:5000] if content else "无内容")
            
        elif cmd == "click":
            url = sys.argv[2]
            selector = sys.argv[3]
            browser.navigate(url)
            browser.click_element(selector)
            print(f"已点击: {selector}")
            
        elif cmd == "type":
            url = sys.argv[2]
            selector = sys.argv[3]
            text = sys.argv[4]
            browser.navigate(url)
            browser.type_text(selector, text)
            print(f"已输入: {text}")
            
        else:
            print(f"未知命令: {cmd}")
            
    finally:
        browser.close()

if __name__ == "__main__":
    main()
