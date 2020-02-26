# 10_dict_merge.py - 字典合并示例

# 传统写法
d1 = {"a": 1, "b": 2}
d2 = {"b": 3, "c": 4}
merged = {**d1, **d2}

# 使用 | 运算符（Python 3.9+）
merged = d1 | d2

# 使用 |= 运算符（Python 3.9+）
d1 |= d2

# 配置合并
base_config = {
    "host": "localhost",
    "port": 8080,
    "debug": False
}

user_config = {
    "debug": True,
    "timeout": 30
}

merged_config = base_config | user_config
# {"host": "localhost", "port": 8080, "debug": True, "timeout": 30}

# 数据聚合
data1 = {"name": "Alice", "age": 25}
data2 = {"city": "Beijing", "country": "China"}
combined = data1 | data2

print("字典合并示例完成")
