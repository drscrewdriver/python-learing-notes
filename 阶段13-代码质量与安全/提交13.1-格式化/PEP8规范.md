# PEP 8 规范

## 缩进

- 使用 4 个空格缩进
- 不要混用 Tab 和空格

```python
def function_name(arg1, arg2):
    """Docstring."""
    if condition:
        return True
    else:
        return False
```

## 命名约定

### 函数和变量

- 使用小写字母和下划线
- 避免单字母命名（除非是循环变量）

```python
def calculate_total_price(items):
    total = 0
    for item in items:
        total += item.price
    return total
```

### 类名

- 使用大写字母和下划线（驼峰命名）

```python
class Calculator:
    def __init__(self):
        self.result = 0
```

### 常量

- 全大写，单词间用下划线分隔

```python
MAX_SIZE = 100
MIN_VALUE = 0
```

## 导入

```python
# 标准库导入
import os
import sys

# 第三方库导入
import requests
import numpy as np

# 本地导入
from mymodule import function_name
from mypackage.subpackage import Class
```

## 文档字符串

```python
def function_name(arg1, arg2):
    """
    函数描述。
    
    参数：
    arg1 -- 描述
    arg2 -- 描述
    
    返回：
    返回值描述
    """
    pass
```

## 代码布局

### 函数定义

```python
def function_name(arg1, arg2, arg3=DEFAULT):
    """Docstring."""
    if arg1 > arg2:
        return arg1
    else:
        return arg2
```

### 类定义

```python
class ClassName:
    """Class docstring."""
    
    class_attribute = 1
    
    def __init__(self, arg1):
        self.instance_attribute = arg1
    
    def method(self, arg1):
        """Method docstring."""
        pass
```

## 最佳实践

1. 保持函数短小精悍
2. 使用有意义的变量名
3. 添加文档字符串
4. 使用类型注解
5. 遵循单一职责原则
