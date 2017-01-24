# yield 表达式深入

## yield 表达式的含义

`yield` 关键字有两种用法：
1. `yield value` - 返回一个值
2. `yield from iterable` - 从可迭代对象中迭代

## yield 表达式 vs return

```python
# return 返回整个结果
def normal_sum(nums):
    total = 0
    for num in nums:
        total += num
    return total

# yield 返回每个中间结果
def yielding_sum(nums):
    total = 0
    for num in nums:
        total += num
        yield total

print(normal_sum([1, 2, 3]))  # 6
print(list(yielding_sum([1, 2, 3])))  # [1, 3, 6]
```

## yield from

`yield from` 用于委托给另一个生成器：

```python
def inner():
    yield 1
    yield 2
    yield 3

def outer():
    yield 0
    yield from inner()
    yield 4

print(list(outer()))  # [0, 1, 2, 3, 4]
```

## yield from 与 for 循环等价

```python
# 使用 for 循环
def process(items):
    for item in items:
        yield item * 2

# 使用 yield from
def process2(items):
    yield from (item * 2 for item in items)

print(list(process([1, 2, 3])))  # [2, 4, 6]
print(list(process2([1, 2, 3])))  # [2, 4, 6]
```

## yield from 的返回值

`yield from` 可以接收子生成器的返回值：

```python
def sub_generator():
    try:
        yield 1
        yield 2
    finally:
        print("Sub generator cleanup")

def main_generator():
    ret = yield from sub_generator()
    print(f"Received: {ret}")

g = main_generator()
next(g)  # 1
next(g)  # 2
# 触发 finally
```

## yield from 与 itertools 结合

```python
from itertools import chain

def first_gen():
    yield 1
    yield 2

def second_gen():
    yield 3
    yield 4

# 使用 yield from 合并生成器
def combined():
    yield from first_gen()
    yield from second_gen()

print(list(combined()))  # [1, 2, 3, 4]
```

## 嵌套 yield from

```python
def flatten(nested):
    for item in nested:
        if isinstance(item, list):
            yield from flatten(item)
        else:
            yield item

nested = [1, [2, 3], [4, [5, 6]]]
print(list(flatten(nested)))  # [1, 2, 3, 4, 5, 6]
```

## yield 表达式的暂停和恢复

```python
def counter(start, end):
    current = start
    while current <= end:
        print(f"At {current}")
        yield current
        current += 1

c = counter(1, 3)
next(c)  # 暂停在 yield 1 处
next(c)  # 恢复并继续
```

## yield 表达式在异常处理中的作用

```python
def safe_generator(items):
    try:
        for item in items:
            yield process(item)
    except ValueError as e:
        print(f"Error: {e}")
        raise
    finally:
        cleanup()

def process(item):
    return item * 2

def cleanup():
    print("Cleanup done")
```

## 总结

| 特性 | 说明 |
|------|------|
| `yield value` | 返回单个值，暂停执行 |
| `yield from iterable` | 委托给子生成器 |
| `yield from` 返回值 | 可以接收子生成器的返回值 |
| 嵌套 yield from | 支持递归展开 |
| 异常处理 | 在 finally 块中执行清理 |

yield 表达式是 Python 生成器的核心，提供了强大的流处理和数据转换能力。
