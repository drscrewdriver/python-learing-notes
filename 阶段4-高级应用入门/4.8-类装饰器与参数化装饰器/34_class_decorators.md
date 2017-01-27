# 类装饰器与参数化装饰器

## 类装饰器基础

类装饰器通过 `__call__` 方法实现装饰器功能：

```python
class logged:
    def __init__(self, func):
        self.func = func
    
    def __call__(self, *args, **kwargs):
        print(f"Calling {self.func.__name__}")
        result = self.func(*args, **kwargs)
        print(f"Finished {self.func.__name__}")
        return result

@logged
def greet(name):
    return f"Hi, {name}"

greet("Alice")
# 输出:
# Calling greet
# Hi, Alice
# Finished greet
```

## 带参数的类装饰器

```python
class timer:
    def __init__(self, func):
        self.func = func
        import time
    
    def __call__(self, *args, **kwargs):
        start = time.time()
        result = self.func(*args, **kwargs)
        elapsed = time.time() - start
        print(f"{self.func.__name__} executed in {elapsed:.4f}s")
        return result

@timer
def slow_function():
    import time
    time.sleep(1)
    return "Done"

slow_function()
# 输出: slow_function executed in 1.0000s
```

## 参数化类装饰器

```python
class repeat:
    def __init__(self, times):
        self.times = times
    
    def __call__(self, func):
        def wrapper(*args, **kwargs):
            for _ in range(self.times):
                result = func(*args, **kwargs)
            return result
        return wrapper

@repeat(3)
def say_hello():
    print("Hello!")

say_hello()
# 输出:
# Hello!
# Hello!
# Hello!
```

## 缓存装饰器类

```python
from functools import wraps

class cached:
    def __init__(self, max_size=100):
        self.max_size = max_size
        self.cache = {}
        self.lock = None  # 线程安全需要锁
    
    def __call__(self, func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            if args in self.cache:
                return self.cache[args]
            result = func(*args, **kwargs)
            if len(self.cache) >= self.max_size:
                # 简单 LRU 策略
                self.cache.pop(next(iter(self.cache)), None)
            self.cache[args] = result
            return result
        return wrapper

@cached(max_size=10)
def fibonacci(n):
    if n < 2:
        return n
    return fibonacci(n-1) + fibonacci(n-2)

print(fibonacci(10))  # 55
```

## 限流装饰器类

```python
class rate_limiter:
    def __init__(self, max_calls):
        self.max_calls = max_calls
        self.call_count = 0
    
    def __call__(self, func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            self.call_count += 1
            if self.call_count > self.max_calls:
                raise Exception("Rate limit exceeded")
            return func(*args, **kwargs)
        return wrapper

@rate_limiter(max_calls=3)
def api_call():
    print("API called")

api_call()
api_call()
api_call()
# 再次调用会抛出异常
```

## 重试装饰器类

```python
from functools import wraps
import time
import random

class retry:
    def __init__(self, max_attempts=3, delay=1):
        self.max_attempts = max_attempts
        self.delay = delay
    
    def __call__(self, func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            attempt = 0
            while attempt < self.max_attempts:
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    attempt += 1
                    if attempt < self.max_attempts:
                        print(f"Attempt {attempt} failed, retrying in {self.delay}s...")
                        time.sleep(self.delay)
            raise Exception(f"All {self.max_attempts} attempts failed")
        return wrapper

@retry(max_attempts=3, delay=0.1)
def flaky_function():
    if random.random() < 0.7:
        raise Exception("Failed")
    return "Success"

print(flaky_function())  # 可能失败后重试成功
```

## 类装饰器 vs 函数装饰器

| 特性 | 函数装饰器 | 类装饰器 |
|------|------------|----------|
| 语法 | `@decorator` | `@decorator` |
| 参数 | 函数装饰器更灵活 | 类装饰器更直观 |
| 状态管理 | 需要外部变量或闭包 | 类属性天然支持 |
| 可读性 | 简洁 | 更清晰 |

## 实际应用场景

### 1. Web 框架中的装饰器

```python
class auth_required:
    def __init__(self, roles=None):
        self.roles = roles or []
    
    def __call__(self, func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            user = get_current_user()
            if user and user.role in self.roles:
                return func(*args, **kwargs)
            raise PermissionError("Not authorized")
        return wrapper

@auth_required(roles=['admin', 'moderator'])
def admin_panel():
    return "Admin panel"
```

### 2. 数据库连接池装饰器

```python
class db_connection:
    def __init__(self, pool):
        self.pool = pool
        self.connection = None
    
    def __call__(self, func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            conn = self.pool.get()
            try:
                return func(*args, **kwargs)
            finally:
                self.pool.return(conn)
        return wrapper
```

## 总结

类装饰器特别适合：
- 需要维护状态的场景（限流、缓存）
- 需要配置参数的场景
- Web 框架中的中间件
