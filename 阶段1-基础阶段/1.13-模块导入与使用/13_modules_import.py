# 13_modules_import.py - 模块导入与使用示例

# 导入模块
import math
import os
import sys

# 使用模块功能
print(math.sqrt(16))
print(math.pi)
print(os.getcwd())

# 从模块导入特定函数
from random import randint, choice

print(randint(1, 100))
print(choice(["apple", "banana", "cherry"]))

# 导入并重命名
import numpy as np
import pandas as pd

# 导入整个模块并访问属性
import datetime
print(datetime.datetime.now())

# 导入模块的所有内容
from collections import *
print(isinstance({}, dict))

# 导入模块中的特定部分
from math import sin, cos, tan
print(sin(0))

# 使用 as 导入
from urllib.parse import urlparse as parse_url
print(parse_url("http://example.com"))

print("模块导入与使用示例完成")
