# 变量与基本数据类型

## 变量

Python 中的变量不需要声明类型：

```python
# 基本类型
name = "Alice"  # 字符串
age = 25        # 整数
height = 1.75   # 浮点数
is_student = True  # 布尔值
```

## 基本数据类型

### 数字类型
- `int` - 整数
- `float` - 浮点数
- `complex` - 复数

### 序列类型
- `str` - 字符串
- `list` - 列表
- `tuple` - 元组
- `bytes` - 字节

### 集合类型
- `set` - 集合
- `frozenset` - 不可变集合

### 映射类型
- `dict` - 字典

### 布尔类型
- `bool` - True/False

### None 类型
- `NoneType` - 表示空值

## 类型转换

```python
# 字符串转整数
age = int("25")

# 浮点数转整数
age = int(25.9)  # 结果为 25

# 列表转字符串
text = str([1, 2, 3])  # "[1, 2, 3]"
```

## 总结

Python 使用动态类型，变量类型在运行时确定。
