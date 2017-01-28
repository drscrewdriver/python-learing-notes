# with 语句

## with 语句基础

`with` 语句用于管理资源，确保资源在使用后正确释放：

```python
# 文件操作
with open('file.txt', 'r') as f:
    content = f.read()
# 文件自动关闭
```

## with 语句的工作原理

```python
# with 语句等价于：
manager = ManagedResource("DB")
manager.__enter__()
try:
    # 使用资源
    result = manager.query("SELECT *")
finally:
    manager.__exit__(None, None, None)
```

## 标准库中的 with 语句

### 文件操作

```python
# 读取文件
with open('file.txt', 'r') as f:
    content = f.read()

# 写入文件
with open('output.txt', 'w') as f:
    f.write('Hello, World!')

# 以二进制模式打开
with open('image.png', 'rb') as f:
    data = f.read()
```

### 网络请求

```python
import socket

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.connect(('example.com', 80))
    s.sendall(b'GET / HTTP/1.1\r\n\r\n')
# 连接自动关闭
```

### 数据库连接

```python
import sqlite3

with sqlite3.connect('database.db') as conn:
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM users')
    rows = cursor.fetchall()
# 连接自动关闭
```

## 上下文管理器装饰器

```python
from contextlib import contextmanager

@contextmanager
def open_file(filepath, mode='r'):
    f = open(filepath, mode)
    try:
        yield f
    finally:
        f.close()

with open_file('file.txt') as f:
    content = f.read()
```

## 嵌套 with 语句

```python
with open('input.txt', 'r') as infile, \
     open('output.txt', 'w') as outfile:
    for line in infile:
        outfile.write(line.upper())
```

## with 语句和异常处理

```python
class SafeResource:
    def __enter__(self):
        print("Acquiring resource")
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        if exc_type:
            print(f"Error occurred: {exc_val}")
        print("Releasing resource")
        return False

with SafeResource() as resource:
    # 执行操作
    pass
# 输出:
# Acquiring resource
# Releasing resource
```

## 抑制异常的 with 语句

```python
from contextlib import contextmanager

@contextmanager
def suppress_errors(*exceptions):
    try:
        yield
    except exceptions:
        pass

with suppress_errors(FileNotFoundError, PermissionError):
    open('nonexistent.txt')  # 不会抛出异常
```

## 使用 yield 的上下文管理器

```python
@contextmanager
def managed_resource(name):
    print(f"Creating {name}")
    resource = {"name": name, "data": None}
    try:
        yield resource
    finally:
        print(f"Cleaning up {name}")

with managed_resource("DB") as db:
    db["data"] = "Some data"
# 输出:
# Creating DB
# Cleaning up DB
```

## 实际应用场景

### 1. 数据库事务

```python
import sqlite3

with sqlite3.connect('database.db') as conn:
    conn.execute('BEGIN')
    try:
        conn.execute('INSERT INTO users VALUES (1, "Alice")')
        conn.execute('INSERT INTO users VALUES (2, "Bob")')
        conn.commit()  # 提交事务
    except:
        conn.rollback()  # 回滚事务
        raise
```

### 2. 日志上下文

```python
from contextlib import contextmanager

@contextmanager
def log_context(logger, level='INFO'):
    logger.info(f"Entering {level} context")
    try:
        yield
    finally:
        logger.info("Exiting context")

with log_context(logger) as ctx:
    # 执行操作
```

### 3. 超时上下文

```python
import time
from contextlib import contextmanager

@contextmanager
def timeout(seconds):
    start = time.time()
    try:
        yield
    finally:
        elapsed = time.time() - start
        if elapsed > seconds:
            raise TimeoutError(f"Operation took {elapsed:.2f}s")

with timeout(5):
    # 执行可能需要 5 秒的操作
    time.sleep(3)
```

## 总结

| 特性 | 说明 |
|------|------|
| 资源管理 | 自动获取和释放资源 |
| 异常安全 | 即使发生异常也能释放资源 |
| 嵌套支持 | 支持多个资源同时管理 |
| 异常抑制 | 可配置是否抑制异常 |

`with` 语句是 Python 中资源管理的标准方式，应优先使用。
