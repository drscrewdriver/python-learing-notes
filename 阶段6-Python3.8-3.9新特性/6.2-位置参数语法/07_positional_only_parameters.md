# 位置参数语法

## 什么是位置参数语法

位置参数语法（`/`）是 Python 3.8 引入的新特性，用于定义只能作为位置参数传递的参数：

```python
def greet(name, /):
    """只能作为位置参数传递"""
    return f"Hello, {name}"

# 正确
greet("Alice")

# 错误
greet(name="Alice")  # TypeError
```

## 混合参数类型

```python
def process(a, b, /, c, d, *, e, f):
    # a, b: 位置或关键字参数
    # c, d: 位置参数
    # e, f: 关键字参数
    pass
```

## 实际应用场景

### 1. API 接口定义

```python
def create_user(name, email, /, password):
    """
    创建用户
    name, email: 必需的位置参数
    password: 位置参数
    """
    pass
```

### 2. 配置函数

```python
def configure(host, port, /, timeout=30, retries=3):
    """
    host, port: 必需的位置参数
    timeout, retries: 可选的位置参数
    """
    pass
```

## 与 *args/**kwargs 的区别

```python
# 传统写法
def func(a, b, *args, **kwargs):
    pass

# 位置参数语法
def func(a, b, /, *args, **kwargs):
    pass
```

## 总结

位置参数语法提高了函数参数的可读性，确保某些参数只能以位置方式传递。
