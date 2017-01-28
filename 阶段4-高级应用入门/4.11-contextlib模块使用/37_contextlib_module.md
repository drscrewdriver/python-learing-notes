# contextlib 模块使用

## contextlib 模块简介

`contextlib` 是 Python 标准库中用于简化上下文管理器创建的模块：

```python
from contextlib import contextmanager, redirect_stdout, redirect_stderr, suppress, ExitStack
```

## contextmanager 装饰器

`@contextmanager` 用于将生成器函数转换为上下文管理器：

```python
from contextlib import contextmanager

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

## 文件操作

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

## 重定向输出

```python
from contextlib import redirect_stdout, redirect_stderr
import sys

with redirect_stdout(sys.stderr):
    print("This goes to stderr")
# 输出重定向到 stderr

with redirect_stderr(sys.stdout):
    print("This goes to stdout")
# 输出重定向到 stdout
```

## 抑制异常

```python
from contextlib import suppress

# 抑制特定异常
with suppress(FileNotFoundError, PermissionError):
    open('nonexistent.txt')

# 抑制所有异常
with suppress(Exception):
    risky_operation()
```

## ExitStack 管理多个上下文

```python
from contextlib import ExitStack

def setup_connection(name):
    print(f"Setting up {name}")
    return f"Connection to {name}"

def cleanup_connection(name):
    print(f"Cleaning up {name}")

with ExitStack() as stack:
    conn1 = stack.enter_context(setup_connection("DB"))
    conn2 = stack.enter_context(setup_connection("Cache"))
    
    # 使用连接
    use_connections(conn1, conn2)

# 自动清理
cleanup_connection("DB")
cleanup_connection("Cache")
```

## 条件上下文管理

```python
from contextlib import contextmanager

@contextmanager
def conditional_context(condition, name):
    if condition:
        print(f"Entering {name}")
        resource = {"name": name}
        try:
            yield resource
        finally:
            print(f"Exiting {name}")
    else:
        print(f"Skipping {name}")

with conditional_context(True, "Setup") as setup:
    with conditional_context(False, "Cleanup") as cleanup:
        pass
```

## 嵌套上下文管理

```python
from contextlib import contextmanager

@contextmanager
def db_connection():
    print("Connecting to DB")
    conn = {"connected": True}
    try:
        yield conn
    finally:
        print("Disconnecting from DB")

@contextmanager
def cache_connection():
    print("Connecting to Cache")
    cache = {"connected": True}
    try:
        yield cache
    finally:
        print("Disconnecting from Cache")

with db_connection() as db, cache_connection() as cache:
    # 使用连接
    pass
```

## 参数化上下文管理器

```python
from contextlib import contextmanager

@contextmanager
def resource_pool(pool_name, max_size):
    print(f"Creating pool {pool_name} with max_size={max_size}")
    pool = {"name": pool_name, "max_size": max_size}
    try:
        yield pool
    finally:
        print(f"Releasing pool {pool_name}")

with resource_pool("DB", 10) as pool:
    pass
```

## 上下文管理器组合

```python
from contextlib import contextmanager

@contextmanager
def logging_context(logger, level='INFO'):
    logger.info(f"Entering {level} context")
    try:
        yield
    finally:
        logger.info("Exiting context")

@contextmanager
def timeout_context(seconds):
    import time
    start = time.time()
    try:
        yield
    finally:
        elapsed = time.time() - start
        if elapsed > seconds:
            raise TimeoutError(f"Operation took {elapsed:.2f}s")

@contextmanager
def combined_context(logger, level, seconds):
    with logging_context(logger, level):
        with timeout_context(seconds):
            yield
```

## 实际应用场景

### 1. 数据库连接池

```python
from contextlib import contextmanager

@contextmanager
def db_connection_pool(pool_name):
    conn = get_connection_from_pool(pool_name)
    try:
        yield conn
    finally:
        return_connection_to_pool(pool_name, conn)
```

### 2. 事务管理

```python
from contextlib import contextmanager

@contextmanager
def transaction(db):
    db.begin_transaction()
    try:
        yield db
        db.commit()
    except:
        db.rollback()
        raise
```

### 3. 临时目录

```python
from contextlib import contextmanager
import tempfile
import os

@contextmanager
def temp_directory():
    tmpdir = tempfile.mkdtemp()
    try:
        yield tmpdir
    finally:
        shutil.rmtree(tmpdir)

with temp_directory() as tmpdir:
    # 在临时目录中操作
    pass
```

## 总结

| 工具 | 用途 |
|------|------|
| `@contextmanager` | 将生成器转换为上下文管理器 |
| `suppress()` | 抑制特定异常 |
| `redirect_stdout()` | 重定向标准输出 |
| `redirect_stderr()` | 重定向标准错误 |
| `ExitStack` | 管理多个上下文 |

`contextlib` 提供了灵活的工具来简化上下文管理器的创建和使用。
