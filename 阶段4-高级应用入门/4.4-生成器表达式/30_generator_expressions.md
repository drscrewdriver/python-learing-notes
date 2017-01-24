# 生成器表达式

## 什么是生成器表达式

生成器表达式是一种简洁的创建生成器的方式，语法与列表推导式类似，但使用圆括号而不是方括号：

```python
# 列表推导式
squares_list = [x * x for x in range(5)]
print(squares_list)  # [0, 1, 4, 9, 16]

# 生成器表达式
squares_gen = (x * x for x in range(5))
print(squares_gen)   # <generator object>
print(list(squares_gen))  # [0, 1, 4, 9, 16]
```

## 内存效率对比

```python
import sys

# 列表推导式 - 立即创建完整列表
list_result = [x * x for x in range(1000000)]
print(f"列表大小：{sys.getsizeof(list_result)} 字节")

# 生成器表达式 - 只创建生成器对象
gen_result = (x * x for x in range(1000000))
print(f"生成器大小：{sys.getsizeof(gen_result)} 字节")
```

## 生成器表达式 vs 列表推导式

| 特性 | 列表推导式 | 生成器表达式 |
|------|------------|--------------|
| 语法 | `[...]` | `(...)` |
| 返回类型 | list | generator |
| 内存使用 | 高（立即计算） | 低（惰性求值） |
| 可遍历多次 | 是 | 否 |

## 基本用法

```python
# 简单生成
evens = (x for x in range(10) if x % 2 == 0)
print(list(evens))  # [0, 2, 4, 6, 8]

# 条件过滤
filtered = (x for x in range(100) if x > 50)
print(list(filtered))  # [51, 52, ..., 99]

# 映射操作
doubled = (x * 2 for x in range(5))
print(list(doubled))  # [0, 2, 4, 6, 8]
```

## 多行生成器表达式

```python
# 多行生成器表达式
points = (
    (x, y)
    for x in range(3)
    for y in range(3)
)

print(list(points))  # [(0, 0), (0, 1), (0, 2), (1, 0), ...]
```

## 嵌套循环

```python
# 生成所有组合
combinations = (
    (x, y, z)
    for x in range(2)
    for y in range(2)
    for z in range(2)
)

print(list(combinations))  # [(0,0,0), (0,0,1), (0,1,0), ..., (1,1,1)]
```

## 生成器表达式与函数结合

```python
def process(items):
    return (x * 2 for x in items if x > 0)

result = process([1, -2, 3, -4, 5])
print(list(result))  # [2, 6, 10]
```

## 使用生成器表达式处理大文件

```python
def read_large_file(filepath):
    with open(filepath, 'r') as f:
        return (line.strip() for line in f)

lines = read_large_file('large.txt')
# 可以多次使用生成器
print(next(lines))
print(next(lines))
```

## 生成器表达式在 for 循环中

```python
# 直接遍历生成器表达式
for square in (x * x for x in range(5)):
    print(square)  # 0, 1, 4, 9, 16

# 过滤
for even in (x for x in range(10) if x % 2 == 0):
    print(even)  # 0, 2, 4, 6, 8
```

## 生成器表达式与 itertools 结合

```python
from itertools import islice

# 获取前 3 个偶数
evens = (x for x in range(100) if x % 2 == 0)
print(list(islice(evens, 3)))  # [0, 2, 4]
```

## 生成器表达式与链式调用

```python
# 链式过滤
filtered = (
    x for x in range(100)
    if x % 2 == 0
    if x > 50
)
print(list(filtered))  # [52, 54, ..., 98]
```

## 实际应用场景

### 1. 处理大日志文件

```python
def parse_log_file(filepath):
    with open(filepath) as f:
        return (line for line in f if 'ERROR' in line)

errors = parse_log_file('app.log')
for error in errors:
    print(error)
```

### 2. 数据管道

```python
def data_pipeline(source, transform, filter_fn):
    return (
        transform(item)
        for item in source
        if filter_fn(transform(item))
    )
```

## 注意事项

1. **生成器只能遍历一次**：
   ```python
   gen = (x for x in range(3))
   print(list(gen))  # [0, 1, 2]
   print(list(gen))  # [] (已耗尽)
   ```

2. **不要混淆生成器表达式和列表推导式**：
   ```python
   # 错误：使用了圆括号但期望列表
   my_list = (x for x in range(3))
   # 应该使用方括号
   my_list = [x for x in range(3)]
   ```

## 总结

生成器表达式是 Python 中内存友好的数据处理方式，特别适合：
- 处理大数据集
- 流式数据处理
- 惰性计算场景
- 内存受限环境
