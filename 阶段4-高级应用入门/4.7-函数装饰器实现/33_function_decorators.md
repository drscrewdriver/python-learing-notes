# 函数装饰器实现

## 基础函数装饰器

```python
from functools import wraps

def timer(func):
    """计时装饰器"""
    @wraps(func)
    def wrapper(*args, **kwargs):
        import time
        start = time.time()
        result = func(*args, **kwargs)
        elapsed = time.time() - start
        print(f"{func.__name__} executed in {elapsed:.4f}s")
        return result
    return wrapper

@timer
def slow_function():
    import time
    time.sleep(1)
    return "Done"

slow_function()
# 输出: timer_function executed in 1.0000s
```

## 参数化装饰器

```python
def repeat(times):
    """重复执行装饰器"""
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            for _ in range(times):
                result = func(*args, **kwargs)
            return result
        return wrapper
    return decorator

@repeat(3)
def say_hello():
    print("Hello!")

say_hello()
# 输出:
# Hello!
# Hello!
# Hello!
```

## 类装饰器

```python
class logged:
    """日志记录装饰器类"""
    def __init__(self, func):
        self.func = func
        @wraps(func)
        def wrapper(*args, **kwargs):
            print(f"Calling {func.__name__}")
            result = func(*args, **kwargs)
            print(f"Finished {func.__name__}")
            return result
        return wrapper
    
    def __call__(self, *args, **kwargs):
        return self.func(*args, **kwargs)

@logged
def greet(name):
    return f"Hi, {name}"

greet("Alice")
# 输出:
# Calling greet
# Hi, Alice
# Finished greet
```

## 类装饰器（简化版）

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
```

## 装饰器工厂

```python
def decorator_factory(prefix):
    """装饰器工厂"""
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            print(f"[{prefix}] {func.__name__} called")
            result = func(*args, **kwargs)
            print(f"[{prefix}] {func.__name__} finished")
            return result
        return wrapper
    return decorator

@decorator_factory("INFO")
def process_data(data):
    return data * 2

process_data([1, 2, 3])
# 输出:
# [INFO] process_data called
# [INFO] process_data finished
```

## 装饰器组合

```python
@timer
@repeat(2)
def say_hello():
    print("Hello!")

say_hello()
# 输出:
# Hello!
# Hello!
# timer_function executed in 0.0000s
# Hello!
# Hello!
# timer_function executed in 0.0000s
```

## 装饰器链

```python
def auth_required(func):
    """认证装饰器"""
    @wraps(func)
    def wrapper(*args, **kwargs):
        if not check_auth():
            raise PermissionError("Not authenticated")
        return func(*args, **kwargs)
    return wrapper

def rate_limit(max_calls=10):
    """限流装饰器"""
    call_count = 0
    
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            nonlocal call_count
            call_count += 1
            if call_count > max_calls:
                raise RateLimitError("Rate limit exceeded")
            return func(*args, **kwargs)
        return wrapper
    return decorator

@auth_required
@rate_limit(max_calls=5)
def get_data():
    return "Sensitive data"
```

## 使用类实现装饰器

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
                raise RateLimitError("Rate limit exceeded")
            return func(*args, **kwargs)
        return wrapper

@rate_limiter(max_calls=3)
def api_call():
    print("API called")

api_call()
api_call()
api_call()
# API called
# API called
# API called
# 再次调用会抛出 RateLimitError
```

## 装饰器最佳实践

1. **使用 @wraps 保留元信息**
2. **避免修改参数签名**
3. **处理异常**
4. **使用类装饰器处理状态**

## 总结

| 类型 | 特点 | 适用场景 |
|------|------|----------|
| 基础装饰器 | 简单函数包装 | 计时、日志 |
| 参数化装饰器 | 接受配置参数 | 重复执行、限流 |
| 类装饰器 | 维护状态 | 限流、缓存 |
| 装饰器工厂 | 生成装饰器 | 灵活配置 |
| 装饰器组合 | 链式应用 | 多层增强 |
