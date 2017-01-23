# 迭代器协议详解

## 什么是迭代器

迭代器是一个实现了 `__iter__()` 和 `__next__()` 方法的对象，它可以：
- 返回自身（`__iter__`）
- 在下一次迭代时返回下一个值（`__next__`），直到抛出 `StopIteration`

## 迭代器协议的核心

```python
# 迭代器协议
class MyIterator:
    def __init__(self, start, end):
        self.current = start
        self.end = end
    
    def __iter__(self):
        """返回迭代器自身"""
        return self
    
    def __next__(self):
        """返回下一个值，抛出 StopIteration 结束迭代"""
        if self.current >= self.end:
            raise StopIteration
        value = self.current
        self.current += 1
        return value

# 使用
it = MyIterator(1, 4)
for num in it:
    print(num)  # 1, 2, 3
```

## 可迭代对象 vs 迭代器

- **可迭代对象**：实现了 `__iter__()`，可以返回一个迭代器
- **迭代器**：实现了 `__iter__()` 和 `__next__()`

```python
# 列表是可迭代对象
lst = [1, 2, 3]
it = iter(lst)  # 从可迭代对象获取迭代器
print(next(it))  # 1
print(next(it))  # 2
```

## 内置的可迭代对象和迭代器

```python
# 列表
lst = [1, 2, 3]
print(isinstance(lst, Iterable))    # True
print(isinstance(lst, Iterator))    # False

# 迭代器
it = iter(lst)
print(isinstance(it, Iterable))     # True
print(isinstance(it, Iterator))     # True
```

## 使用迭代器的常见模式

### 1. for 循环

```python
for item in iterable:
    # 处理 item
    pass
```

### 2. next() 函数

```python
it = iter([1, 2, 3])
print(next(it))  # 1
print(next(it))  # 2
print(next(it))  # 3
# next(it) 会抛出 StopIteration
```

### 3. itertools 工具

```python
from itertools import islice, chain, cycle, repeat

# 切片
list(islice(range(10), 3))  # [0, 1, 2]

# 合并
list(chain([1, 2], [3, 4]))  # [1, 2, 3, 4]

# 循环
list(cycle([1, 2, 3]))  # [1, 2, 3, 1, 2, 3, ...]

# 重复
list(repeat(42, 3))  # [42, 42, 42]
```

## 自定义可迭代对象

```python
class RangeLike:
    def __init__(self, start, end, step=1):
        self.start = start
        self.end = end
        self.step = step
    
    def __iter__(self):
        return self
    
    def __next__(self):
        if self.step > 0 and self.current >= self.end:
            raise StopIteration
        if self.step < 0 and self.current <= self.end:
            raise StopIteration
        value = self.current
        self.current += self.step
        return value
    
    def __getitem__(self, index):
        # 支持列表式索引
        if index < 0:
            # 处理负索引
            pass
        return self.current

r = RangeLike(0, 10, 2)
print(list(r))  # [0, 2, 4, 6, 8]
```

## 迭代器与生成器的区别

- **迭代器**：手动实现 `__iter__` 和 `__next__`
- **生成器**：使用 `yield` 关键字，更简洁

```python
# 迭代器类
class Counter:
    def __init__(self, start, end):
        self.current = start
        self.end = end
    
    def __iter__(self):
        return self
    
    def __next__(self):
        if self.current >= self.end:
            raise StopIteration
        result = self.current
        self.current += 1
        return result

# 生成器函数
def counter(start, end):
    current = start
    while current < end:
        yield current
        current += 1

# 两者等价
print(list(Counter(1, 4)))  # [1, 2, 3]
print(list(counter(1, 4)))  # [1, 2, 3]
```

## 迭代器协议总结

| 方法 | 作用 | 返回类型 |
|------|------|----------|
| `__iter__()` | 返回迭代器自身 | 迭代器对象 |
| `__next__()` | 返回下一个值 | 值 或 抛出 StopIteration |

## 实际应用

迭代器协议是 Python 中很多高级特性的基础：
- for 循环
- 列表推导式
- 生成器
- itertools 模块
- 装饰器（如 `@cache`）

理解迭代器协议有助于编写更 Pythonic 的代码。
