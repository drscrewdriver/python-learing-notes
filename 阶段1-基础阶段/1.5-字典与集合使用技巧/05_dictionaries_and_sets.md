# 字典与集合使用技巧

## 字典 (Dictionary)

字典是键值对的集合，键必须是可哈希的：

```python
# 创建字典
empty_dict = {}
dict1 = {"name": "Alice", "age": 25}
dict2 = dict(name="Alice", age=25)
dict3 = dict(name="Bob", age=30)

# 访问元素
print(dict1["name"])  # "Alice"
print(dict1.get("city"))  # None (如果键不存在)

# 修改和添加
dict1["age"] = 26
dict1["city"] = "Beijing"

# 删除元素
del dict1["city"]
removed = dict1.pop("age")  # 删除并返回

# 遍历字典
for key in dict1:
    print(key, dict1[key])

for key, value in dict1.items():
    print(key, value)
```

## 集合 (Set)

集合是元素的无序集合，元素必须是可哈希的：

```python
# 创建集合
empty_set = set()
set1 = {1, 2, 3, 3, 2, 1}  # {1, 2, 3}
set2 = frozenset([1, 2, 3])  # 不可变集合

# 集合操作
set1.add(4)
set1.remove(2)
set1.discard(5)  # 如果不存在也不报错

# 集合运算
set_a = {1, 2, 3}
set_b = {3, 4, 5}

set_a & set_b  # {3} 交集
set_a | set_b  # {1, 2, 3, 4, 5} 并集
set_a - set_b  # {1, 2} 差集
set_a ^ set_b  # {1, 2, 4, 5} 对称差集
```

## 字典推导式

```python
# 基本推导式
squares = {x: x**2 for x in range(5)}
# {0: 0, 1: 1, 2: 4, 3: 9, 4: 16}

# 条件推导式
evens = {x: x**2 for x in range(10) if x % 2 == 0}
# {0: 0, 2: 4, 4: 16, 6: 36, 8: 64}

# 交换键值
inverted = {v: k for k, v in squares.items()}
```

## defaultdict

```python
from collections import defaultdict

# 创建带默认值的字典
int_dict = defaultdict(int)
str_dict = defaultdict(str)
list_dict = defaultdict(list)

int_dict["a"] += 1  # 自动初始化为 0
str_dict["b"] += "x"  # 自动初始化为空字符串
```

## Counter

```python
from collections import Counter

# 创建计数器
counter = Counter(["a", "b", "a", "c", "a", "b", "a"])
# Counter({'a': 4, 'b': 2, 'c': 1})

# 常用操作
counter.most_common(2)  # [('a', 4), ('b', 2)]
counter["d"] = 0  # 如果不存在，自动初始化为 0
```

## 总结

字典适合键值对存储，集合适合去重和集合运算。
