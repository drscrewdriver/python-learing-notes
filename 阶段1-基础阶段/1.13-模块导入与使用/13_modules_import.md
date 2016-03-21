# 模块导入与使用

## 学习目标

- 掌握模块导入的基本语法
- 学会使用 from...import 导入特定成员
- 理解模块别名和__name__ 变量
- 了解 Python 标准库常用模块

## 模块基础

模块是包含 Python 代码的文件，可以定义函数、类和变量。

### 创建模块

创建一个名为`math_utils.py`的文件：

```python
# math_utils.py
def add(a, b):
    """两个数相加"""
    return a + b

def multiply(a, b):
    """两个数相乘"""
    return a * b

PI = 3.14159
```

### 导入整个模块

```python
# 导入整个模块
import math_utils

print(math_utils.add(2, 3))        # 5
print(math_utils.multiply(4, 5))    # 20
print(math_utils.PI)                # 3.14159

# 访问模块的__name__
print(math_utils.__name__)  # math_utils
print(math_utils.__doc__)   # 模块文档字符串
```

### 从模块导入特定成员

```python
# 从模块导入特定函数
from math_utils import add, multiply

print(add(2, 3))        # 5
print(multiply(4, 5))   # 20

# 导入特定变量
from math_utils import PI
print(PI)  # 3.14159

# 导入所有成员（不推荐，产生命名冲突）
from math_utils import *
print(add(2, 3))  # 5
```

### 给模块起别名

```python
import math_utils as mu

print(mu.add(2, 3))      # 5
print(mu.multiply(4, 5)) # 20

# 使用 as 导入函数
from math_utils import add as add_numbers
print(add_numbers(3, 4))  # 7
```

### 导入子模块

```python
# 假设有一个包：my_package/
#   my_package/__init__.py
#   my_package/math.py
#   my_package/string.py

import my_package.math as m
print(m.add(1, 2))

from my_package import math
print(math.multiply(3, 4))

from my_package.math import add
print(add(5, 6))
```

## Python 标准库

### math 模块

```python
import math

print(math.pi)              # 3.141592653589793
print(math.sqrt(16))        # 4.0
print(math.sin(math.pi/2))  # 1.0
print(math.cos(0))          # 1.0
print(math.log(100, 10))    # 2.0
print(math.log10(100))      # 2.0
print(math.floor(3.7))      # 3.0
print(math.ceil(3.2))       # 4.0
print(math.pow(2, 3))       # 8.0
```

### random 模块

```python
import random

print(random.random())          # 0 到 1 之间的随机小数
print(random.randint(1, 10))    # 1 到 10 之间的随机整数
print(random.uniform(1.0, 5.0)) # 1.0 到 5.0 之间的随机浮点数
print(random.choice([1, 2, 3])) # 从列表中随机选择一个元素
print(random.sample([1, 2, 3, 4, 5], 3))  # 随机选择 3 个元素
print(random.shuffle([1, 2, 3]))           # 原地打乱列表
```

### datetime 模块

```python
from datetime import datetime, date, time

# 当前日期和时间
now = datetime.now()
print(now)  # 2016-03-21 14:37:52.123456

# 当前日期
today = date.today()
print(today)  # 2016-03-21

# 创建特定日期和时间
birthday = datetime(1990, 1, 1, 12, 0, 0)
print(birthday)  # 1990-01-01 12:00:00

# 日期和时间操作
print(now.year)      # 2016
print(now.month)     # 3
print(now.day)       # 21
print(now.hour)      # 14
print(now.minute)    # 37
print(now.second)    # 52

# 日期运算
from datetime import timedelta
one_day_later = now + timedelta(days=1)
print(one_day_later)  # 2016-03-22 14:37:52.123456

# 时间差
later = datetime(2016, 3, 22, 15, 0, 0)
delta = later - now
print(delta)  # 1 day, 0:22:08.876544
```

### json 模块

```python
import json

# 将 Python 对象转换为 JSON 字符串
data = {"name": "张三", "age": 25, "city": "北京"}
json_str = json.dumps(data)
print(json_str)  # {"name": "张三", "age": 25, "city": "北京"}

# 将 JSON 字符串转换为 Python 对象
data_obj = json.loads(json_str)
print(data_obj["name"])  # 张三

# 从文件读取 JSON
with open("data.json", "r", encoding="utf-8") as f:
    data = json.load(f)

# 写入 JSON 到文件
with open("data.json", "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)
```

### os 模块

```python
import os

# 获取当前工作目录
print(os.getcwd())

# 列出目录内容
print(os.listdir("."))

# 创建目录
os.makedirs("new_folder", exist_ok=True)

# 删除文件
os.remove("file.txt")

# 删除目录（空目录）
os.rmdir("empty_folder")

# 获取文件信息
file_path = "example.txt"
if os.path.exists(file_path):
    print(f"文件大小：{os.path.getsize(file_path)} 字节")
    print(f"文件修改时间：{os.path.getmtime(file_path)}")
```

## 模块搜索路径

```python
import sys

# 查看模块搜索路径
print(sys.path)

# 通常包含：
# - 当前目录
# - PYTHONPATH 环境变量指定的目录
# - Python 标准库路径
```

## 学习要点

- ✅ 使用 import 导入整个模块
- ✅ 使用 from...import 导入特定成员
- ✅ 使用 as 给模块或成员起别名
- ✅ 避免使用 from...import *
- ✅ 了解常用标准库模块

## 注意事项

- ⚠️ 模块名不要与 Python 内置函数或变量名冲突
- ⚠️ 导入模块会执行模块中的所有顶层代码
- ⚠️ 使用__name__ == "__main__"定义主程序入口
- ⚠️ 避免循环导入（模块互相导入）

## 下一步计划

接下来我们将学习标准库初探，包括：
- os 和 os.path 模块
- sys 模块
- pathlib 模块
- 文件操作
- 路径操作
