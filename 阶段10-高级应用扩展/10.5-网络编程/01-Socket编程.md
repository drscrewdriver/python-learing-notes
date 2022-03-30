# 01-Socket 编程

## TCP 编程

TCP（传输控制协议）提供可靠的、面向连接的通信。

```python
import socket

# 服务器端
def tcp_server():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind(('localhost', 8080))
    server.listen(5)
    print("TCP Server listening on port 8080")
    
    while True:
        client, addr = server.accept()
        print(f"Connected from {addr}")
        
        data = client.recv(1024)
        if data:
            print(f"Received: {data.decode()}")
            client.send(b"Hello, Client!")
        
        client.close()

# 客户端
def tcp_client():
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client.connect(('localhost', 8080))
    
    client.send(b"Hello, Server!")
    response = client.recv(1024)
    print(f"Response: {response.decode()}")
    
    client.close()
```

## UDP 编程

UDP（用户数据报协议）提供无连接的、不可靠的通信。

```python
import socket

# UDP 服务器
def udp_server():
    server = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    server.bind(('localhost', 8080))
    print("UDP Server listening on port 8080")
    
    while True:
        data, addr = server.recvfrom(1024)
        print(f"Received from {addr}: {data.decode()}")
        
        server.sendto(b"Hello, UDP Client!", addr)

# UDP 客户端
def udp_client():
    client = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    
    client.sendto(b"Hello, UDP Server!", ('localhost', 8080))
    response, addr = client.recvfrom(1024)
    print(f"Response from {addr}: {response.decode()}")
    
    client.close()
```

## 自定义协议

### 协议设计

```python
import struct

class CustomProtocol:
    """自定义协议封装"""
    
    @staticmethod
    def encode(message_type: str, data: bytes) -> bytes:
        """编码消息"""
        # 消息格式: [类型长度1字节][类型][数据长度4字节][数据]
        type_bytes = message_type.encode('utf-8')
        type_len = len(type_bytes)
        data_len = len(data)
        
        return struct.pack(
            f'<B{type_len}sI{data_len}s',
            type_len,
            type_bytes,
            data_len,
            data
        )
    
    @staticmethod
    def decode(data: bytes) -> tuple[str, bytes]:
        """解码消息"""
        # 解析消息头
        type_len = struct.unpack('<B', data[:1])[0]
        message_type = data[1:1+type_len].decode('utf-8')
        data_len = struct.unpack('<I', data[1+type_len:5+type_len])[0]
        message_data = data[5+type_len:]
        
        return message_type, message_data

# 使用示例
message = CustomProtocol.encode("CMD", b"START")
msg_type, msg_data = CustomProtocol.decode(message)
print(f"Type: {msg_type}, Data: {msg_data}")
```

### 协议框架

```python
import socket
import json
import struct

class ProtocolFrame:
    """协议帧"""
    
    HEADER_SIZE = 8  # 4字节长度 + 4字节类型
    
    def __init__(self, data_type: str, payload: bytes):
        self.data_type = data_type
        self.payload = payload
    
    def to_bytes(self) -> bytes:
        """转换为字节"""
        header = struct.pack('<II', len(self.payload), self._type_hash())
        return header + self.payload
    
    @classmethod
    def from_bytes(cls, data: bytes) -> 'ProtocolFrame':
        """从字节创建"""
        if len(data) < cls.HEADER_SIZE:
            raise ValueError("Data too short")
        
        payload_len, type_hash = struct.unpack('<II', data[:cls.HEADER_SIZE])
        payload = data[cls.HEADER_SIZE:cls.HEADER_SIZE + payload_len]
        
        return cls(cls._hash_to_type(type_hash), payload)
    
    def _type_hash(self) -> int:
        """类型哈希"""
        return hash(self.data_type) & 0xFFFFFFFF

# 使用
frame = ProtocolFrame("JSON", b'{"key": "value"}')
bytes_data = frame.to_bytes()
frame2 = ProtocolFrame.from_bytes(bytes_data)
```

## 最佳实践

### 1. Socket 选项设置

```python
import socket

def create_socket():
    """创建优化的 socket"""
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    
    # 重用地址
    sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    
    # 设置缓冲区大小
    sock.setsockopt(socket.SOL_SOCKET, socket.SO_SNDBUF, 64*1024)
    sock.setsockopt(socket.SOL_SOCKET, socket.SO_RCVBUF, 64*1024)
    
    # 设置超时
    sock.settimeout(30)
    
    # 禁用 Nagle 算法（减少延迟）
    sock.setsockopt(socket.SOL_TCP, socket.TCP_NODELAY, 1)
    
    return sock
```

### 2. 异常处理

```python
import socket

def safe_socket_operation():
    """安全的 socket 操作"""
    sock = None
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.connect(('example.com', 80))
        sock.sendall(b"GET / HTTP/1.1\r\n\r\n")
        response = sock.recv(4096)
        return response
    except socket.timeout:
        print("Connection timed out")
    except socket.error as e:
        print(f"Socket error: {e}")
    finally:
        if sock:
            sock.close()
```

### 3. 多线程处理

```python
import socket
import threading
from queue import Queue

class ThreadedServer:
    def __init__(self, host='0.0.0.0', port=8080, max_workers=10):
        self.host = host
        self.port = port
        self.max_workers = max_workers
        self.workers = []
        self.queue = Queue()
    
    def start(self):
        server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        server.bind((self.host, self.port))
        server.listen(100)
        
        print(f"Server started on {self.host}:{self.port}")
        
        # 启动工作线程
        for _ in range(self.max_workers):
            thread = threading.Thread(target=self.worker)
            thread.daemon = True
            thread.start()
            self.workers.append(thread)
        
        # 接受连接
        while True:
            client, addr = server.accept()
            self.queue.put((client, addr))
    
    def worker(self):
        """工作线程"""
        while True:
            try:
                client, addr = self.queue.get()
                self.handle_client(client, addr)
            except Exception as e:
                print(f"Worker error: {e}")
    
    def handle_client(self, client: socket.socket, addr):
        """处理客户端"""
        try:
            data = client.recv(1024)
            if data:
                client.sendall(b"Hello from threaded server!")
        finally:
            client.close()

# server = ThreadedServer()
# server.start()
```

### 4. 超时和重试

```python
import socket
import time

class RetryClient:
    def __init__(self, host: str, port: int, timeout: int = 5, max_retries: int = 3):
        self.host = host
        self.port = port
        self.timeout = timeout
        self.max_retries = max_retries
    
    def send_with_retry(self, data: bytes) -> bytes:
        """重试发送"""
        for attempt in range(self.max_retries):
            try:
                sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                sock.settimeout(self.timeout)
                
                sock.connect((self.host, self.port))
                sock.sendall(data)
                
                response = sock.recv(4096)
                sock.close()
                
                return response
            
            except socket.timeout:
                print(f"Timeout on attempt {attempt + 1}")
            except socket.error as e:
                print(f"Error on attempt {attempt + 1}: {e}")
            
            if attempt < self.max_retries - 1:
                time.sleep(1)  # 等待后重试
        
        raise Exception("All retries failed")

# client = RetryClient('localhost', 8080)
# response = client.send_with_retry(b"Hello")
```

## 常见问题

### 1. 端口已占用

```python
# 解决方法
import socket

sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
sock.bind(('localhost', 8080))
```

### 2. 连接超时

```python
import socket

sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
sock.settimeout(5)  # 5 秒超时
sock.connect(('example.com', 80))
```

### 3. 数据接收不完整

```python
def recv_all(sock: socket.socket, bufsize: int = 4096) -> bytes:
    """接收所有数据"""
    data = b""
    while True:
        chunk = sock.recv(bufsize)
        if not chunk:
            break
        data += chunk
    return data
```