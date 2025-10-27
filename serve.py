#!/usr/bin/env python3
"""
简单的静态文件服务器，直接从templates目录提供文件
"""
import http.server
import socketserver
import os

class CustomHTTPRequestHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        # 设置工作目录为templates文件夹
        super().__init__(*args, directory="templates", **kwargs)
    
    def do_GET(self):
        # 如果访问根路径，提供index.html
        if self.path == '/' or self.path == '':
            self.path = '/index.html'
        
        # 调用父类方法处理请求
        return super().do_GET()

def run_server(port=8000):
    with socketserver.TCPServer(("", port), CustomHTTPRequestHandler) as httpd:
        print(f"服务器运行在 http://localhost:{port}")
        print("按 Ctrl+C 停止服务器")
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\n服务器已停止")

if __name__ == "__main__":
    run_server()