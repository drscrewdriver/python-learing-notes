# 优化技巧

## 列表推导式 vs map/filter

```python
# 列表推导式（推荐）
squares = [x * x for x in range(10)]

# map（较慢）
squares = list(map(lambda x: x * x, range(10)))
```

## 局部变量优化

```python
# 优化：使用局部变量
def sum_list(items):
    total = 0  # 局部变量更快
    for item in items:
        total += item
    return total
```

## 避免全局变量

```python
# 优化：使用参数传递
def process(data):
    return data * 2

# 避免：全局变量
global_count = 0
def increment():
    global global_count
    global_count += 1
```

## 使用生成器

```python
# 优化：使用生成器而不是列表
def process_items(items):
    for item in items:
        yield item * 2

# 而不是
def process_items(items):
    return [item * 2 for item in items]
```

## 使用__slots__

```python
# 优化：减少内存使用
class Point:
    __slots__ = ['x', 'y']
    
    def __init__(self, x, y):
        self.x = x
        self.y = y
```

## 使用 functools.lru_cache

```python
from functools import lru_cache

@lru_cache(maxsize=128)
def fibonacci(n):
    if n < 2:
        return n
    return fibonacci(n-1) + fibonacci(n-2)
```

## 使用内置函数

```python
# 优化：使用内置函数
sum(range(100))  # 比 for 循环快

# 而不是
total = 0
for i in range(100):
    total += i
```

## 使用 sum() 替代循环

```python
# 优化
result = sum(numbers)

# 而不是
total = 0
for n in numbers:
    total += n
```

## 总结

优化技巧是提升 Python 代码性能的重要手段。
