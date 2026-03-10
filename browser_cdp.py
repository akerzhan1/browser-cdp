#!/usr/bin/env python3
"""
Chrome DevTools Protocol (CDP) 浏览器控制
直接连接 localhost:9222
"""
import requests
import websocket
import json
import time
from urllib.parse import urlencode

class BrowserCDP:
    def __init__(self, cdp_url="http://localhost:9222"):
        self.cdp_url = cdp_url
        self.ws = None
        self.session_id = None
        
    def get_pages(self):
        """获取所有页面"""
        try:
            r = requests.get(f"{self.cdp_url}/json/list", timeout=5)
            return r.json()
        except Exception as e:
            print(f"获取页面失败: {e}")
            return []
    
    def new_page(self, url="about:blank"):
        """新建页面"""
        try:
            r = requests.put(f"{self.cdp_url}/json/new?{urlencode({'url': url})}", timeout=5)
            return r.json()
        except Exception as e:
            print(f"新建页面失败: {e}")
            return None
    
    def connect_page(self, page_id=None):
        """连接指定页面或第一个可用页面"""
        pages = self.get_pages()
        if not pages:
            # 没有页面则创建
            page = self.new_page()
            if page:
                ws_url = page.get('webSocketDebuggerUrl')
            else:
                return False
        else:
            # 使用第一个页面
            ws_url = pages[0].get('webSocketDebuggerUrl')
        
        try:
            self.ws = websocket.create_connection(ws_url, timeout=10)
            print(f"已连接到页面: {ws_url[:50]}...")
            return True
        except Exception as e:
            print(f"连接页面失败: {e}")
            return False
    
    def send_command(self, method, params=None):
        """发送CDP命令"""
        if not self.ws:
            print("未连接页面")
            return None
        
        cmd = {
            "id": int(time.time() * 1000),
            "method": method,
            "params": params or {}
        }
        
        try:
            self.ws.send(json.dumps(cmd))
            response = self.ws.recv()
            return json.loads(response)
        except Exception as e:
            print(f"发送命令失败: {e}")
            return None
    
    def navigate(self, url):
        """导航到URL"""
        result = self.send_command("Page.navigate", {"url": url})
        print(f"导航到: {url}")
        time.sleep(2)  # 等待加载
        return result
    
    def get_document(self):
        """获取页面DOM"""
        # 先获取根节点
        result = self.send_command("DOM.getDocument")
        if result and 'result' in result:
            return result['result'].get('root')
        return None
    
    def query_selector(self, selector):
        """查询元素"""
        root = self.get_document()
        if not root:
            return None
        
        result = self.send_command("DOM.querySelector", {
            "nodeId": root['nodeId'],
            "selector": selector
        })
        if result and 'result' in result:
            return result['result'].get('nodeId')
        return None
    
    def click_element(self, selector):
        """点击元素"""
        node_id = self.query_selector(selector)
        if not node_id:
            print(f"未找到元素: {selector}")
            return False
        
        # 获取元素位置
        result = self.send_command("DOM.getBoxModel", {"nodeId": node_id})
        if result and 'result' in result:
            model = result['result']['model']
            # 计算中心点
            x = (model['content'][0] + model['content'][2]) / 2
            y = (model['content'][1] + model['content'][5]) / 2
            
            # 发送点击事件
            self.send_command("Input.dispatchMouseEvent", {
                "type": "mousePressed",
                "x": x,
                "y": y,
                "button": "left",
                "clickCount": 1
            })
            self.send_command("Input.dispatchMouseEvent", {
                "type": "mouseReleased",
                "x": x,
                "y": y,
                "button": "left",
                "clickCount": 1
            })
            print(f"点击元素: {selector} ({x}, {y})")
            return True
        return False
    
    def type_text(self, selector, text):
        """在元素中输入文本"""
        node_id = self.query_selector(selector)
        if not node_id:
            print(f"未找到元素: {selector}")
            return False
        
        # 聚焦元素
        self.send_command("DOM.focus", {"nodeId": node_id})
        
        # 输入文本
        for char in text:
            self.send_command("Input.dispatchKeyEvent", {
                "type": "char",
                "text": char
            })
        print(f"输入文本: {text}")
        return True
    
    def get_content(self):
        """获取页面内容"""
        result = self.send_command("Runtime.evaluate", {
            "expression": "document.documentElement.outerHTML"
        })
        if result and 'result' in result:
            return result['result'].get('result', {}).get('value')
        return None
    
    def screenshot(self, path=None):
        """截图"""
        result = self.send_command("Page.captureScreenshot")
        if result and 'result' in result:
            import base64
            data = result['result'].get('data')
            if path and data:
                with open(path, 'wb') as f:
                    f.write(base64.b64decode(data))
                print(f"截图保存: {path}")
            return data
        return None
    
    def close(self):
        """关闭连接"""
        if self.ws:
            self.ws.close()
            print("已断开连接")

# 使用示例
if __name__ == "__main__":
    browser = BrowserCDP()
    
    # 连接页面
    if browser.connect_page():
        # 导航到百度
        browser.navigate("https://www.baidu.com")
        
        # 截图
        browser.screenshot(r"C:\Users\Administrator\.openclaw\workspace\baidu.png")
        
        # 关闭
        browser.close()
