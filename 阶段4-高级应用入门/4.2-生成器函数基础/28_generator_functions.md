# 生成器函数基础

## 什么是生成器函数

生成器函数是一个使用 `yield` 关键字的函数。当调用生成器函数时，它返回一个生成器对象，而不是立即执行函数体。

## 生成器 vs 普通函数

```python
# 普通函数
def normal_function(n):
    result = []
    for i in range(n):
        result.append(i * i)
    return result

# 生成器函数
def generator_function(n):
    for i in range(n):
        yield i * i

print(normal_function(3))  # [0, 1, 4]
print(generator_function(3))  # <generator object>
print(list(generator_function(3)))  # [0, 1, 4]
```

## yield 的工作原理

```python
def count_up_to(n):
    i = 0
    while i < n:
        yield i
        i += 1

g = count_up_to(3)
print(next(g))  # 0
print(next(g))  # 1
print(next(g))  # 2
print(next(g))  # 抛出 StopIteration
```

## 暂停和恢复执行

生成器函数在执行 `yield` 时会暂停，下次调用 `next()` 时从暂停处继续：

```python
def fibonacci(n):
    a, b = 0, 1
    for _ in range(n):
        yield a
        a, b = b, a + b

fib = fibonacci(5)
print(next(fib))  # 0
print(next(fib))  # 1
print(next(fib))  # 1
print(next(fib))  # 2
print(next(fib))  # 3
```

## 使用 for 循环遍历生成器

```python
def squares(n):
    for i in range(n):
        yield i * i

for square in squares(5):
    print(square)  # 0, 1, 4, 9, 16
```

## 生成器的内存优势

生成器是惰性求值的，只生成需要的值：

```python
# 普通列表 - 占用内存
squares_list = [i * i for i in range(1000000)]

# 生成器 - 按需生成
squares_gen = (i * i for i in range(1000000))

# 遍历生成器
for square in squares_gen:
    if square > 1000000:
        break
```

## 在函数中使用 yield

一旦函数中包含 `yield`，它就变成了生成器函数：

```python
def process_data(data):
    for item in data:
        if item > 0:
            yield item * 2
        else:
            yield item

result = process_data([1, -1, 2, -2, 3])
print(list(result))  # [2, -1, 4, -2, 6]
```

## 生成器表达式的对比

```python
# 生成器表达式 - 返回生成器对象
gen_expr = (x * x for x in range(5))
print(type(gen_expr))  # <class 'generator'>

# 列表推导式 - 返回列表
list_expr = [x * x for x in range(5)]
print(type(list_expr))  # <class 'list'>
```

## 生成器函数的高级用法

### 1. 带状态的生成器

```python
def stateful_generator(start):
    current = start
    while True:
        yield current
        current += 1

g = stateful_generator(1)
print(next(g))  # 1
print(next(g))  # 2
print(next(g))  # 3
```

### 2. 可重置的生成器

```python
def resettable_generator(items):
    for item in items:
        yield item * 2

g1 = resettable_generator([1, 2, 3])
print(list(g1))  # [2, 4, 6]

# 生成器只能遍历一次
print(list(g1))  # []
```

## 生成器与迭代器协议

生成器函数自动实现了迭代器协议：

```python
def my_generator():
    yield 1
    yield 2
    yield 3

g = my_generator()
print(hasattr(g, '__iter__'))  # True
print(hasattr(g, '__next__'))  # True
print(g.__iter__ is g)  # True (生成器是自身的迭代器)
```

## 实际应用场景

### 1. 读取大文件

```python
def read_large_file(filepath):
    with open(filepath, 'r') as f:
        for line in f:
            yield line.strip()

for line in read_large_file('large_file.txt'):
    process(line)
```

### 2. 数据流处理

```python
def data_pipeline(source, transform, filter_fn):
    for item in source:
        transformed = transform(item)
        if filter_fn(transformed):
            yield transformed
```

## 总结

| 特性 | 普通函数 | 生成器函数 |
|------|----------|------------|
| 返回值 | 立即返回 | 返回生成器对象 |
| 内存使用 | 一次性计算 | 惰性求值 |
| 执行时机 | 调用时立即执行 | 调用时返回对象 |
| 暂停/恢复 | 不支持 | 支持 |

生成器函数是处理大数据流和实现惰性求值的强大工具。
