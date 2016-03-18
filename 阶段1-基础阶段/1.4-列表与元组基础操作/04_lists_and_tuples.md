# 列表与元组基础操作

## 列表 (List)

列表是有序的可变序列：

```python
# 创建列表
numbers = [1, 2, 3, 4, 5]
mixed = [1, "hello", 3.14, True]
empty = []
list_from_range = list(range(5))  # [0, 1, 2, 3, 4]
```

## 列表操作

```python
# 索引和切片
numbers = [0, 1, 2, 3, 4, 5]
print(numbers[0])    # 0
print(numbers[2:5])  # [2, 3, 4]
print(numbers[-1])   # 5

# 常用方法
numbers.append(6)       # [0, 1, 2, 3, 4, 5, 6]
numbers.insert(0, -1)   # [-1, 0, 1, 2, 3, 4, 5, 6]
numbers.remove(3)       # 删除第一个 3
numbers.pop()           # 删除并返回最后一个元素
numbers.clear()         # 清空列表
```

## 列表推导式

```python
# 基本推导式
squares = [x**2 for x in range(10)]

# 条件推导式
evens = [x for x in range(20) if x % 2 == 0]

# 嵌套推导式
matrix = [[i*j for j in range(3)] for i in range(3)]
```

## 元组 (Tuple)

元组是有序的不可变序列：

```python
# 创建元组
empty_tuple = ()
single = (42,)
two_items = (1, 2)
mixed = (1, "hello", 3.14)
```

## 元组操作

```python
# 解包
a, b = (1, 2)

# 嵌套元组
point = (1, 2, 3)
x, y, z = point

# 元组是不可变的
# tuple[0] = 1  # 这会报错
```

## 列表 vs 元组

| 特性 | 列表 | 元组 |
|------|------|------|
| 可变性 | 可变 | 不可变 |
| 性能 | 稍慢 | 稍快 |
| 用途 | 收集可变化数据 | 收集固定数据 |

## 总结

列表适合需要修改的集合，元组适合固定不变的集合。
