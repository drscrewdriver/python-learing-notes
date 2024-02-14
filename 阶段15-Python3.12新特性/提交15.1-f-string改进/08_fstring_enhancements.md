# f-string 增强

## 什么是 f-string 增强

f-string 增强是 Python 3.8 引入的特性，允许在 f-string 中使用属性访问和调用方法：

```python
# 传统写法
user = User("Alice", 25)
print(f"Name: {user.name}, Age: {user.get_age()}")

# f-string 增强
print(f"Name: {user.name}, Age: {user.get_age()}")
```

## 属性访问

```python
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

person = Person("Alice", 25)

# f-string 增强
print(f"{person.name}")           # Alice
print(f"{person.age}")            # 25
print(f"{person.name.upper()}")   # ALICE
```

## 方法调用

```python
# 调用方法
print(f"{person.get_greeting()}")  # Hello, Alice!

# 链式调用
print(f"{person.name.upper()!r}")  # 'ALICE'
```

## 实际应用场景

### 1. 日志记录

```python
from datetime import datetime

logger = Logger()
print(f"{datetime.now()} - {logger.get_level()}")
```

### 2. 数据格式化

```python
user = User(name="Alice", email="alice@example.com")
print(f"{user.name} <{user.email}>")
```

## 注意事项

- f-string 增强只支持属性访问和简单的函数调用
- 不支持复杂的表达式

## 总结

f-string 增强使代码更简洁，特别是在格式化输出时。
