# 上下文管理器协议

## 什么是上下文管理器

上下文管理器是一个实现了 `__enter__()` 和 `__exit__()` 方法的对象，用于资源管理：

```python
class ManagedResource:
    def __init__(self, name):
        self.name = name
        self.open = False
    
    def __enter__(self):
        print(f"Opening {self.name}")
        self.open = True
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        print(f"Closing {self.name}")
        self.open = False

with ManagedResource("DB") as db:
    db.query("SELECT *")
# 输出:
# Opening DB
# Closing DB
```

## with 语句的工作原理

```python
# with 语句等价于：
manager = ManagedResource("DB")
manager.__enter__()
try:
    # 使用资源
    manager.query("SELECT *")
finally:
    manager.__exit__(None, None, None)
```

## 标准库中的上下文管理器

### file

```python
with open('file.txt', 'r') as f:
    content = f.read()
# 文件自动关闭
```

### contextlib.contextmanager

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

## 自定义上下文管理器类

```python
class Timer:
    def __init__(self, name):
        self.name = name
    
    def __enter__(self):
        import time
        self.start = time.time()
        print(f"Starting {self.name}")
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        elapsed = time.time() - self.start
        print(f"Finished {self.name} in {elapsed:.2f}s")
        return False

with Timer("Task 1"):
    # 执行耗时操作
    pass
# 输出:
# Starting Task 1
# Finished Task 1 in 0.50s
```

## 上下文管理器协议

| 方法 | 作用 | 返回值 |
|------|------|--------|
| `__enter__()` | 进入上下文时调用 | 返回资源对象 |
| `__exit__(exc_type, exc_val, exc_tb)` | 退出上下文时调用 | 返回 True 抑制异常 |

## 异常处理

```python
class SafeFile:
    def __init__(self, filepath):
        self.filepath = filepath
    
    def __enter__(self):
        self.file = open(self.filepath, 'r')
        return self.file
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        if exc_type is not None:
            print(f"Error occurred: {exc_val}")
        self.file.close()
        return False

try:
    with SafeFile('nonexistent.txt') as f:
        content = f.read()
except FileNotFoundError:
    print("File not found")
# 输出:
# Error occurred: [Errno 2] No such file or directory
# File not found
```

## 抑制异常的上下文管理器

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

## 嵌套上下文管理器

```python
with Timer("Task 1") as t1, Timer("Task 2") as t2:
    t1.start = time.time()
    t2.start = time.time()
    # 执行任务
    pass

print(f"Task 1 took {time.time() - t1.start:.2f}s")
print(f"Task 2 took {time.time() - t2.start:.2f}s")
```

## 实际应用场景

### 1. 数据库连接

```python
class Database:
    def __init__(self, connection_string):
        self.connection_string = connection_string
        self.connection = None
    
    def __enter__(self):
        self.connection = self.connect()
        return self.connection
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        if self.connection:
            self.connection.close()
        return False
    
    def connect(self):
        print("Connecting to database")
        return "Connection"
    
    def query(self, sql):
        print(f"Executing: {sql}")

with Database("mysql://localhost") as db:
    db.query("SELECT * FROM users")
# 输出:
# Connecting to database
# Executing: SELECT * FROM users
```

### 2. 日志上下文

```python
class LogContext:
    def __init__(self, logger):
        self.logger = logger
        self.context = {}
    
    def __enter__(self):
        self.logger.info("Entering context")
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        if exc_type:
            self.logger.error(f"Error in context: {exc_val}")
        else:
            self.logger.info("Exiting context")
        return False

with LogContext(logger) as ctx:
    ctx.context["user_id"] = "123"
    # 执行操作
```

## 总结

上下文管理器是 Python 中管理资源的标准方式，用于：
- 资源获取和释放（文件、数据库连接等）
- 异常处理
- 资源清理
- 上下文信息传递
