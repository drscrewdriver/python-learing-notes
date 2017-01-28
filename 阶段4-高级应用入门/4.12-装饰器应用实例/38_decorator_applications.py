# 38_decorator_applications.py - 装饰器应用实例

# 时间戳日志装饰器
import time
import functools

def log_execution_time(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        end = time.perf_counter()
        print(f"{func.__name__} executed in {end - start:.4f} seconds")
        return result
    return wrapper

@log_execution_time
def process_data(data):
    time.sleep(1)
    return sum(data)

print(process_data(range(1000000)))

# 参数验证装饰器
def validate_params(*required_params):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            if len(args) < len(required_params):
                raise TypeError(f"Missing required parameters: {required_params}")
            return func(*args, **kwargs)
        return wrapper
    return decorator

@validate_params('name', 'age')
def create_user(name, age, email):
    return {"name": name, "age": age, "email": email}

print(create_user("Alice", 25, "alice@example.com"))

# 重试装饰器
from functools import wraps

def retry(max_attempts=3, delay=1):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            last_exception = None
            for attempt in range(max_attempts):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    last_exception = e
                    if attempt < max_attempts - 1:
                        print(f"Attempt {attempt + 1} failed, retrying in {delay} seconds...")
                        time.sleep(delay)
            if last_exception:
                raise last_exception
        return wrapper
    return decorator

@retry(max_attempts=3, delay=0.1)
def risky_operation():
    import random
    if random.random() < 0.7:
        raise ValueError("Operation failed")
    return "Success"

print(risky_operation())

# 缓存装饰器
from functools import lru_cache

@lru_cache(maxsize=128)
def fibonacci(n):
    if n < 2:
        return n
    return fibonacci(n-1) + fibonacci(n-2)

print(fibonacci(35))

# 性能分析装饰器
import cProfile
import pstats

def profile_function(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        profiler = cProfile.Profile()
        profiler.enable()
        result = func(*args, **kwargs)
        profiler.disable()
        stats = pstats.Stats(profiler)
        stats.sort_stats('cumulative')
        stats.print_stats(10)
        return result
    return wrapper

@profile_function
def compute():
    total = 0
    for i in range(1000000):
        total += i ** 2
    return total

print(compute())

print("装饰器应用实例完成")
