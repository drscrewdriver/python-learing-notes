# 02-HTTP 编程

## 使用 socket 实现 HTTP

```python
import socket

def http_get(host: str, path: str = "/"):
    """简单的 HTTP GET 请求"""
    # 创建 socket
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    
    # 连接服务器
    sock.connect((host, 80))
    
    # 发送请求
    request = f"GET {path} HTTP/1.1\r\nHost: {host}\r\nConnection: close\r\n\r\n"
    sock.sendall(request.encode())
    
    # 接收响应
    response = b""
    while True:
        data = sock.recv(1024)
        if not data:
            break
        response += data
    
    sock.close()
    
    # 解析响应
    headers, body = response.split(b"\r\n\r\n", 1)
    return headers.decode(), body.decode()

# 使用
headers, body = http_get("httpbin.org", "/get")
print(headers)
print(body)
```

## 高级 HTTP 客户端

```python
import socket
import ssl
from urllib.parse import urlparse

class HTTPClient:
    def __init__(self, timeout: int = 10):
        self.timeout = timeout
    
    def request(self, url: str, method: str = "GET", headers: dict = None) -> dict:
        """发送 HTTP 请求"""
        parsed = urlparse(url)
        host = parsed.netloc
        path = parsed.path or "/"
        
        # 创建 socket
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(self.timeout)
        
        # 连接
        sock.connect((host, 80))
        
        # 构建请求
        request_lines = [f"{method} {path} HTTP/1.1"]
        request_lines.append(f"Host: {host}")
        
        if headers:
            for key, value in headers.items():
                request_lines.append(f"{key}: {value}")
        
        request_lines.append("Connection: close")
        request_lines.append("")
        
        request = "\r\n".join(request_lines)
        sock.sendall(request.encode())
        
        # 接收响应
        response = self._recv_all(sock)
        sock.close()
        
        return self._parse_response(response)
    
    def _recv_all(self, sock: socket.socket) -> bytes:
        """接收所有数据"""
        data = b""
        while True:
            chunk = sock.recv(4096)
            if not chunk:
                break
            data += chunk
        return data
    
    def _parse_response(self, data: bytes) -> dict:
        """解析响应"""
        parts = data.split(b"\r\n\r\n", 1)
        headers = parts[0].decode()
        body = parts[1] if len(parts) > 1 else b""
        
        header_lines = headers.split("\r\n")
        status_line = header_lines[0]
        
        return {
            "status_line": status_line,
            "headers": self._parse_headers(header_lines[1:]),
            "body": body.decode()
        }
    
    def _parse_headers(self, header_lines: list) -> dict:
        """解析 headers"""
        headers = {}
        for line in header_lines:
            if ":" in line:
                key, value = line.split(":", 1)
                headers[key.strip()] = value.strip()
        return headers

# 使用
client = HTTPClient()
response = client.request("httpbin.org/get")
print(f"Status: {response['status_line']}")
print(f"Content-Type: {response['headers'].get('Content-Type')}")
```

## HTTP 响应式服务器

```python
import socket
import threading
from datetime import datetime

class HTTPServer:
    def __init__(self, host='0.0.0.0', port=8080):
        self.host = host
        self.port = port
        self.server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    
    def start(self):
        self.server.bind((self.host, self.port))
        self.server.listen(10)
        print(f"Server started on http://{self.host}:{self.port}")
        
        while True:
            client, addr = self.server.accept()
            thread = threading.Thread(
                target=self.handle_request,
                args=(client, addr)
            )
            thread.daemon = True
            thread.start()
    
    def handle_request(self, client: socket.socket, addr):
        """处理 HTTP 请求"""
        try:
            request = client.recv(4096).decode()
            if not request:
                return
            
            # 解析请求
            lines = request.split('\r\n')
            method, path, version = lines[0].split(' ')
            
            # 构建响应
            status = "200 OK"
            content_type = "text/html"
            
            if path == '/':
                body = self._index_page()
            elif path.startswith('/time'):
                body = self._time_page()
            else:
                status = "404 Not Found"
                body = "<h1>404 Not Found</h1>"
            
            response = self._build_response(status, content_type, body)
            client.sendall(response.encode())
        
        except Exception as e:
            print(f"Error: {e}")
        finally:
            client.close()
    
    def _build_response(self, status: str, content_type: str, body: str) -> str:
        """构建 HTTP 响应"""
        response = (
            f"HTTP/1.1 {status}\r\n"
            f"Content-Type: {content_type}\r\n"
            f"Content-Length: {len(body)}\r\n"
            f"Date: {datetime.now().strftime('%a, %d %b %Y %H:%M:%S GMT')}\r\n"
            f"Connection: close\r\n"
            f"\r\n"
            f"{body}"
        )
        return response
    
    def _index_page(self) -> str:
        """首页"""
        return """
        <html>
        <head><title>Simple HTTP Server</title></head>
        <body>
            <h1>Welcome!</h1>
            <p>This is a simple Python HTTP server.</p>
            <ul>
                <li><a href="/time">Show current time</a></li>
            </ul>
        </body>
        </html>
        """
    
    def _time_page(self) -> str:
        """时间页面"""
        current_time = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        return f"""
        <html>
        <head><title>Current Time</title></head>
        <body>
            <h1>Current Time</h1>
            <p>Server time: {current_time}</p>
            <p><a href="/">Back to home</a></p>
        </body>
        </html>
        """

# 服务器示例
# server = HTTPServer()
# server.start()
```