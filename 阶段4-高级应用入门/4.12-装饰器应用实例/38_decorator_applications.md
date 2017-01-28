# 装饰器应用实例

## 日志记录装饰器

```python
from functools import wraps
import time

def log(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        elapsed = time.time() - start
        print(f"{func.__name__} took {elapsed:.4f}s")
        return result
    return wrapper

@log
def slow_function():
    import time
    time.sleep(1)
    return "Done"

slow_function()
# 输出: slow_function took 1.0000s
```

## 缓存装饰器

```python
from functools import lru_cache

@lru_cache(maxsize=128)
def fibonacci(n):
    if n < 2:
        return n
    return fibonacci(n-1) + fibonacci(n-2)

print(fibonacci(35))  # 快速计算
```

## 参数验证装饰器

```python
def validate_params(**required):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            for param in required:
                if param not in kwargs:
                    raise TypeError(f"Missing required parameter: {param}")
            return func(*args, **kwargs)
        return wrapper
    return decorator

@validate_params(name='string', age='int')
def create_user(name, age):
    return f"User {name}, {age} years old"

create_user("Alice", 25)
# create_user("Bob")  # TypeError: Missing required parameter: age
```

## 限流装饰器

```python
from functools import wraps

class RateLimiter:
    def __init__(self, max_calls, window):
        self.max_calls = max_calls
        self.window = window
        self.calls = []
    
    def __call__(self, func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            import time
            now = time.time()
            self.calls = [t for t in self.calls if now - t < self.window]
            
            if len(self.calls) >= self.max_calls:
                oldest = min(self.calls)
                wait_time = self.window - (now - oldest) + 0.1
                print(f"Rate limited, wait {wait_time:.1f}s")
                time.sleep(wait_time)
                self.calls = [t for t in self.calls if now - t < self.window]
            
            self.calls.append(time.time())
            return func(*args, **kwargs)
        return wrapper

@RateLimiter(max_calls=10, window=60)
def api_call():
    print("API called")

for _ in range(15):
    api_call()
```

## 重试装饰器

```python
from functools import wraps
import time
import random

def retry(max_attempts=3, delay=1, exceptions=(Exception,)):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            attempt = 0
            while attempt < max_attempts:
                try:
                    return func(*args, **kwargs)
                except exceptions as e:
                    attempt += 1
                    if attempt < max_attempts:
                        print(f"Attempt {attempt} failed, retrying in {delay}s...")
                        time.sleep(delay)
            raise Exception(f"All {max_attempts} attempts failed")
        return wrapper
    return decorator

@retry(max_attempts=3, delay=0.1)
def flaky_function():
    if random.random() < 0.7:
        raise Exception("Failed")
    return "Success"

print(flaky_function())  # 可能失败后重试成功
```

## 权限检查装饰器

```python
def require_role(role):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            user = get_current_user()
            if not user or user.role != role:
                raise PermissionError(f"User {user.name} does not have {role} role")
            return func(*args, **kwargs)
        return wrapper
    return decorator

@require_role('admin')
def admin_panel():
    return "Admin panel"

@require_role('moderator')
def moderate_posts():
    return "Moderation panel"
```

## 性能分析装饰器

```python
from functools import wraps
import cProfile
import pstats

def profile(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        pr = cProfile.Profile()
        pr.enable()
        result = func(*args, **kwargs)
        pr.disable()
        s = pstats.Stats(pr)
        s.sort_stats('cumulative')
        s.print_stats(10)
        return result
    return wrapper

@profile
def heavy_computation():
    total = 0
    for i in range(1000000):
        total += i * i
    return total
```

## 请求日志装饰器

```python
from functools import wraps
import logging

logger = logging.getLogger(__name__)

def request_log():
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            logger.info(f"Calling {func.__name__}")
            result = func(*args, **kwargs)
            logger.info(f"Finished {func.__name__}")
            return result
        return wrapper
    return decorator

@request_log()
def fetch_data():
    return "Data"
```

## 装饰器组合实例

```python
@log
@require_role('admin')
@retry(max_attempts=2, delay=0.1)
def admin_operation():
    if random.random() < 0.5:
        raise Exception("Operation failed")
    return "Admin operation completed"
```

## 实际应用场景

### 1. API 限流

```python
@RateLimiter(max_calls=100, window=60)
def api_call():
    return make_api_call()
```

### 2. 数据库查询缓存

```python
@lru_cache(maxsize=1000)
def get_user(user_id):
    return query_database(f"SELECT * FROM users WHERE id = {user_id}")
```

### 3. 敏感操作审计

```python
@audit_log(operation="DELETE")
def delete_user(user_id):
    delete_from_database(user_id)
```

## 总结

装饰器的典型应用包括：
- 日志记录
- 性能分析
- 缓存
- 限流
- 重试
- 权限检查
- 参数验证

装饰器是 Python 中实现横切关注点的强大工具。
