# 标准库初探

## 学习目标

- 掌握 os 和 os.path 模块的使用
- 学会使用 sys 模块获取系统信息
- 理解 json 模块的数据序列化
- 掌握 collections 模块的数据结构

## os 模块

os 模块提供了与操作系统交互的功能。

### 目录操作

```python
import os

# 获取当前工作目录
current_dir = os.getcwd()
print(f"当前目录：{current_dir}")

# 列出目录内容
files = os.listdir(".")
print(f"文件列表：{files}")

# 创建目录
os.makedirs("test_dir", exist_ok=True)

# 删除目录
os.rmdir("empty_dir")  # 只能删除空目录
os.removedirs("dir1/dir2")  # 递归删除空目录

# 删除文件
os.remove("test.txt")

# 重命名/移动文件
os.rename("old_name.txt", "new_name.txt")
```

### 路径操作

```python
# 获取绝对路径
abs_path = os.path.abspath("test.txt")
print(f"绝对路径：{abs_path}")

# 判断路径是否存在
exists = os.path.exists("test.txt")
print(f"文件是否存在：{exists}")

# 判断是否为目录
is_dir = os.path.isdir("test_dir")
print(f"是否为目录：{is_dir}")

# 获取文件信息
if os.path.exists("test.txt"):
    stat = os.stat("test.txt")
    print(f"文件大小：{stat.st_size} 字节")
    print(f"修改时间：{stat.st_mtime}")
    print(f"创建时间：{stat.st_ctime}")
```

## sys 模块

sys 模块提供了与 Python 解释器交互的功能。

### 系统信息

```python
import sys

# 获取 Python 版本
print(f"Python 版本：{sys.version}")
print(f"Python 主版本：{sys.version_info.major}")
print(f"Python 次版本：{sys.version_info.minor}")

# 获取命令行参数
print(f"命令行参数：{sys.argv}")
# 示例：python script.py arg1 arg2
# sys.argv[0] = "script.py"
# sys.argv[1] = "arg1"
# sys.argv[2] = "arg2"

# 获取标准输入/输出/错误
print(f"标准输入：{sys.stdin}")
print(f"标准输出：{sys.stdout}")
print(f"标准错误：{sys.stderr}")

# 退出程序
# sys.exit(0)  # 0 表示正常退出
# sys.exit(1)  # 非零表示异常退出
```

### 平台信息

```python
import sys

print(f"平台：{sys.platform}")  # win32, darwin, linux
print(f"字节序：{sys.byteorder}")  # little, big
print(f"默认编码：{sys.getdefaultencoding()}")
print(f"文件编码：{sys.getfilesystemencoding()}")
print(f"标准输入编码：{sys.getfilesystemencoding()}")
```

## json 模块

json 模块用于处理 JSON 数据。

### 序列化（Python 对象 → JSON）

```python
import json

# Python 对象转 JSON 字符串
data = {
    "name": "张三",
    "age": 25,
    "city": "北京",
    "skills": ["python", "java", "c++"]
}
json_str = json.dumps(data, ensure_ascii=False, indent=2)
print(f"JSON 字符串:\n{json_str}")

# 列表转 JSON
list_data = [1, 2, 3, "a", "b", "c"]
list_json = json.dumps(list_data)
print(f"列表 JSON: {list_json}")
```

### 反序列化（JSON → Python 对象）

```python
# JSON 字符串转 Python 对象
json_str = '{"name": "张三", "age": 25}'
parsed_data = json.loads(json_str)
print(f"解析后的数据：{parsed_data}")
print(f"姓名：{parsed_data['name']}")
print(f"年龄：{parsed_data['age']}")
```

### 文件操作

```python
# 写入 JSON 文件
data = {
    "name": "张三",
    "age": 25,
    "city": "北京"
}

with open("data.json", "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

# 从 JSON 文件读取
with open("data.json", "r", encoding="utf-8") as f:
    loaded_data = json.load(f)
    print(f"从文件读取的数据：{loaded_data}")
```

### 高级用法

```python
# 处理嵌套的 JSON
nested = {
    "user": {
        "name": "张三",
        "address": {
            "city": "北京",
            "district": "朝阳区"
        }
    }
}

# 访问嵌套数据
city = nested["user"]["address"]["city"]
print(f"城市：{city}")

# 处理 None 值
data_with_none = {"name": "张三", "age": None}
json_str = json.dumps(data_with_none)
print(f"包含 None 的 JSON: {json_str}")
```

## collections 模块

collections 模块提供了额外的数据结构。

### Counter - 计数器

```python
from collections import Counter

# 从可迭代对象创建计数器
fruits = ["apple", "banana", "apple", "orange", "banana", "apple"]
fruit_count = Counter(fruits)
print(f"水果计数：{fruit_count}")
# Counter({'apple': 3, 'banana': 2, 'orange': 1})

# 常用方法
print(f"苹果数量：{fruit_count['apple']}")
print(f"出现最多的水果：{fruit_count.most_common(1)}")
print(f"出现次数最多的前 3 个：{fruit_count.most_common(3)}")

# 计数器运算
count1 = Counter("abracadabra")
count2 = Counter("abracadabra")
print(f"相同：{count1 == count2}")
print(f"差集：{count1 - count2}")  # 移除共有的元素
```

### defaultdict - 默认字典

```python
from collections import defaultdict

# 创建默认字典
# int() 返回 0，list() 返回 []，str() 返回 ''
word_lengths = defaultdict(int)
words = ["hello", "world", "python", "hello", "world"]
for word in words:
    word_lengths[word] += 1
print(f"单词出现次数：{dict(word_lengths)}")

# 分组
groups = defaultdict(list)
numbers = [1, 2, 3, 4, 5, 6]
for num in numbers:
    groups[num % 3].append(num)
print(f"分组结果：{dict(groups)}")
# {0: [3, 6], 1: [1, 4], 2: [2, 5]}
```

### deque - 双端队列

```python
from collections import deque

# 创建双端队列
d = deque([1, 2, 3])
print(f"初始队列：{d}")

# 从右端添加
d.append(4)
print(f"右端添加后：{d}")

# 从左端添加
d.appendleft(0)
print(f"左端添加后：{d}")

# 从左端删除
d.popleft()
print(f"左端删除后：{d}")

# 从右端删除
d.pop()
print(f"右端删除后：{d}")

# 旋转
d.rotate(1)  # 向右旋转 1 位
print(f"旋转后：{d}")
d.rotate(-1)  # 向左旋转 1 位
print(f"逆旋转后：{d}")
```

## 常用标准库模块

### re - 正则表达式

```python
import re

# 匹配字符串
pattern = r"\d+"
text = "Price: 100, Quantity: 5"
match = re.search(pattern, text)
if match:
    print(f"匹配到：{match.group()}")

# 查找所有匹配
matches = re.findall(r"\d+", text)
print(f"所有数字：{matches}")

# 替换
new_text = re.sub(r"\d+", "XXX", text)
print(f"替换后：{new_text}")
```

### itertools - 迭代器工具

```python
import itertools

# chain - 连接迭代器
list1 = [1, 2, 3]
list2 = [4, 5, 6]
result = list(itertools.chain(list1, list2))
print(f"连接结果：{result}")

# cycle - 循环迭代器
result = list(itertools.islice(itertools.cycle([1, 2, 3]), 5))
print(f"循环结果：{result}")

# product - 笛卡尔积
result = list(itertools.product([1, 2], ['a', 'b']))
print(f"笛卡尔积：{result}")
```

## 学习要点

- ✅ os 模块提供系统操作功能
- ✅ sys 模块提供解释器信息
- ✅ json 模块处理 JSON 数据
- ✅ collections 提供高效数据结构
- ✅ 了解其他常用标准库模块

## 注意事项

- ⚠️ 使用 os 操作文件前检查路径是否存在
- ⚠️ JSON 处理注意编码问题
- ⚠️ Counter 运算返回新的 Counter 对象
- ⚠️ deque 适合频繁在两端添加/删除

## 下一步计划

接下来我们将学习异常处理基础，包括：
- try-except 语句
- 异常层次结构
- 异常处理最佳实践
- 自定义异常类
