# 05_dictionaries_and_sets.py - 字典与集合示例

# 字典操作
empty_dict = {}
dict1 = {"name": "Alice", "age": 25}
dict2 = dict(name="Alice", age=25)
dict3 = dict(name="Bob", age=30)

# 访问元素
print(dict1["name"])  # "Alice"
print(dict1.get("city"))  # None

# 修改和添加
dict1["age"] = 26
dict1["city"] = "Beijing"

# 删除元素
del dict1["city"]
removed = dict1.pop("age")

# 遍历字典
for key in dict1:
    print(key, dict1[key])

for key, value in dict1.items():
    print(key, value)

# 集合操作
empty_set = set()
set1 = {1, 2, 3, 3, 2, 1}  # {1, 2, 3}
set2 = frozenset([1, 2, 3])

# 集合运算
set_a = {1, 2, 3}
set_b = {3, 4, 5}

set_a & set_b  # {3} 交集
set_a | set_b  # {1, 2, 3, 4, 5} 并集
set_a - set_b  # {1, 2} 差集
set_a ^ set_b  # {1, 2, 4, 5} 对称差集

print("字典与集合示例完成")
