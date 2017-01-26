# 33_function_decorators.py - 函数装饰器示例

# 简单计数装饰器
def count_calls(func):
    call_count = 0
    
    def wrapper(*args, **kwargs):
        nonlocal call_count
        call_count += 1
        result = func(*args, **kwargs)
        print(f"{func.__name__} called {call_count} times")
        return result
    return wrapper

@count_calls
def greet(name):
    return f"Hello, {name}!"

print(greet("Alice"))
print(greet("Bob"))

# 性能装饰器
import time

def performance(func):
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        print(f"{func.__name__} took {end - start:.4f} seconds")
        return result
    return wrapper

@performance
def slow_function(n):
    total = 0
    for i in range(n):
        total += i ** 2
    return total

print(slow_function(1000000))

# 带缓存的装饰器
from functools import lru_cache

@lru_cache(maxsize=128)
def fibonacci(n):
    if n < 2:
        return n
    return fibonacci(n-1) + fibonacci(n-2)

print(fibonacci(35))

# 带参数的装饰器工厂
def retry(max_attempts=3):
    def decorator(func):
        import functools
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(max_attempts):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    if attempt == max_attempts - 1:
                        raise
                    print(f"Attempt {attempt + 1} failed, retrying...")
            return None
        return wrapper
    return decorator

@retry(max_attempts=3)
def risky_operation():
    import random
    if random.random() < 0.7:
        raise ValueError("Operation failed")
    return "Success"

print(risky_operation())

print("函数装饰器示例完成")
