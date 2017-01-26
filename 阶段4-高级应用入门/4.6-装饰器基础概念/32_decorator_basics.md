# 装饰器基础概念

## 什么是装饰器

装饰器是一个可以修改或增强函数行为的函数，它接受一个函数作为参数，并返回一个新的函数。

## 装饰器的基本语法

```python
def decorator(func):
    def wrapper(*args, **kwargs):
        print("Before function call")
        result = func(*args, **kwargs)
        print("After function call")
        return result
    return wrapper

@decorator
def say_hello(name):
    print(f"Hello, {name}!")

say_hello("Alice")
# 输出:
# Before function call
# Hello, Alice!
# After function call
```

## 等价写法

```python
def say_hello(name):
    print(f"Hello, {name}!")

say_hello = decorator(say_hello)  # 等价于 @decorator
```

## 装饰器的本质

装饰器本质上是函数式编程中的高阶函数：

```python
# 装饰器
def my_decorator(func):
    def wrapper(*args, **kwargs):
        print("Decorator wrapper")
        return func(*args, **kwargs)
    return wrapper

# 等价写法
def my_decorator(func):
    def wrapper(*args, **kwargs):
        print("Decorator wrapper")
        result = func(*args, **kwargs)
        return result
    return wrapper

@my_decorator
def greet(name):
    return f"Hi, {name}"

greet("World")  # 等价于 my_decorator(greet)("World")
```

## 装饰器参数

装饰器可以接受参数：

```python
def repeat(times):
    def decorator(func):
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

## 保留原函数的元信息

使用 `functools.wraps` 保留原函数的元信息：

```python
from functools import wraps

def my_decorator(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        print(f"Calling {func.__name__}")
        return func(*args, **kwargs)
    return wrapper

@my_decorator
def greet(name):
    """Greet someone"""
    return f"Hi, {name}"

print(greet.__name__)  # greet (不是 wrapper)
print(greet.__doc__)   # Greet someone
```

## 装饰器模式

```python
def logger(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        import time
        start = time.time()
        result = func(*args, **kwargs)
        elapsed = time.time() - start
        print(f"{func.__name__} completed in {elapsed:.2f}s")
        return result
    return wrapper

@logger
def slow_function():
    import time
    time.sleep(2)
    return "Done"

slow_function()
# 输出:
# slow_function completed in 2.00s
```

## 总结

| 特性 | 说明 |
|------|------|
| 语法 | `@decorator` 等价于 `func = decorator(func)` |
| 参数 | 可以接受参数：`@decorator(param)` |
| 元信息 | 使用 `@wraps(func)` 保留原函数信息 |
| 灵活性 | 可以修改函数行为、添加日志、缓存等 |

装饰器是 Python 中函数式编程的重要概念。
