# 联合类型运算符

## 什么是联合类型运算符

联合类型运算符（`|`）是 Python 3.10 引入的新特性，用于创建联合类型：

```python
# 传统写法
from typing import Union
def process(value: Union[int, str]) -> str:
    ...

# 使用 | 运算符
def process(value: int | str) -> str:
    ...
```

## 实际应用场景

### 1. 函数参数

```python
def greet(name: str | None):
    if name:
        print(f"Hello, {name}")
```

### 2. 返回类型

```python
def get_user(user_id: int) -> User | None:
    ...
```

## 总结

联合类型运算符使类型提示更简洁。
