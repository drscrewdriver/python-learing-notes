# 字典合并

## 什么是字典合并

字典合并是 Python 3.9 引入的新特性（`|` 和 `|=` 运算符），但也可以在 3.8 中使用：

```python
# 传统写法
d1 = {"a": 1, "b": 2}
d2 = {"b": 3, "c": 4}
merged = {**d1, **d2}

# 使用 | 运算符（Python 3.9+）
merged = d1 | d2

# 使用 |= 运算符（Python 3.9+）
d1 |= d2
```

## 实际应用场景

### 1. 配置合并

```python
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
```

### 2. 数据聚合

```python
data1 = {"name": "Alice", "age": 25}
data2 = {"city": "Beijing", "country": "China"}
combined = data1 | data2
```

## 注意事项

- `|` 运算符会创建新字典
- `|=` 运算符会就地修改字典
- 后一个字典的值会覆盖前一个字典的值

## 总结

字典合并使代码更简洁，特别是在配置管理和数据聚合时。
