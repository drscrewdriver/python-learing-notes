# 迭代器工具

## itertools 模块简介

`itertools` 是 Python 标准库中提供的高效迭代器工具集合，用于处理迭代器：

```python
import itertools

# 基本用法
for item in itertools.count():
    print(item)
    if item >= 5:
        break
```

## itertools.count

无限计数迭代器：

```python
import itertools

# 基本用法
counter = itertools.count(start=0, step=1)
print(list(itertools.islice(counter, 5)))  # [0, 1, 2, 3, 4]

# 自定义起始值和步长
counter = itertools.count(start=10, step=2)
print(list(itertools.islice(counter, 3)))  # [10, 12, 14]
```

## itertools.cycle

无限循环迭代器：

```python
import itertools

colors = ['red', 'green', 'blue']
color_cycle = itertools.cycle(colors)

print(list(itertools.islice(color_cycle, 6)))  # ['red', 'green', 'blue', 'red', 'green', 'blue']
```

## itertools.repeat

重复迭代器：

```python
import itertools

# 无限重复
repeat_iter = itertools.repeat(42)
print(list(itertools.islice(repeat_iter, 3)))  # [42, 42, 42]

# 指定重复次数
repeat_iter = itertools.repeat(42, times=5)
print(list(repeat_iter))  # [42, 42, 42, 42, 42]
```

## itertools.chain

连接多个迭代器：

```python
import itertools

list1 = [1, 2, 3]
list2 = [4, 5, 6]
list3 = [7, 8, 9]

chained = itertools.chain(list1, list2, list3)
print(list(chained))  # [1, 2, 3, 4, 5, 6, 7, 8, 9]
```

## itertools.zip_longest

处理长度不同的迭代器：

```python
import itertools

list1 = ['a', 'b']
list2 = [1, 2, 3]

zipped = itertools.zip_longest(list1, list2, fillvalue=None)
print(list(zipped))  # [('a', 1), ('b', 2), (None, 3)]
```

## itertools.islice

切片迭代器：

```python
import itertools

numbers = range(10)

# 获取前 3 个
print(list(itertools.islice(numbers, 3)))  # [0, 1, 2]

# 从索引 3 开始
print(list(itertools.islice(numbers, 3, 6)))  # [3, 4, 5]

# 步长为 2
print(list(itertools.islice(numbers, None, None, 2)))  # [0, 2, 4, 6, 8]
```

## itertools.dropwhile

跳过满足条件的元素：

```python
import itertools

numbers = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]

# 跳过小于 5 的元素
dropped = itertools.dropwhile(lambda x: x < 5, numbers)
print(list(dropped))  # [5, 6, 7, 8, 9]
```

## itertools.takewhile

取满足条件的元素：

```python
import itertools

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9]

# 取小于 5 的元素
taken = itertools.takewhile(lambda x: x < 5, numbers)
print(list(taken))  # [1, 2, 3, 4]
```

## itertools.groupby

分组迭代器：

```python
import itertools

numbers = [1, 1, 1, 2, 2, 3, 3, 3, 3]

for key, group in itertools.groupby(numbers):
    print(f"Key: {key}, Group: {list(group)}")
```

## itertools.combinations

组合迭代器：

```python
import itertools

items = ['a', 'b', 'c']

# 所有 2 个元素的组合
print(list(itertools.combinations(items, 2)))  # [('a', 'b'), ('a', 'c'), ('b', 'c')]

# 所有 2 到 3 个元素的组合
print(list(itertools.combinations(items, 2)))
print(list(itertools.combinations(items, 3)))
```

## itertools.permutations

排列迭代器：

```python
import itertools

items = ['a', 'b', 'c']

# 所有 2 个元素的排列
print(list(itertools.permutations(items, 2)))  # [('a', 'b'), ('a', 'c'), ('b', 'a'), ...]
```

## itertools.product

笛卡尔积：

```python
import itertools

list1 = [1, 2]
list2 = ['a', 'b']

# 笛卡尔积
print(list(itertools.product(list1, list2)))  # [(1, 'a'), (1, 'b'), (2, 'a'), (2, 'b')]
```

## itertools.accumulate

累积求和：

```python
import itertools
import operator

numbers = [1, 2, 3, 4]

# 默认加法
print(list(itertools.accumulate(numbers)))  # [1, 3, 6, 10]

# 自定义操作
print(list(itertools.accumulate(numbers, operator.mul)))  # [1, 2, 6, 24]
```

## itertools.combinations_with_replacement

可重复组合：

```python
import itertools

items = ['a', 'b', 'c']

# 允许重复的组合
print(list(itertools.combinations_with_replacement(items, 2)))
# [('a', 'a'), ('a', 'b'), ('a', 'c'), ('b', 'b'), ('b', 'c'), ('c', 'c')]
```

## itertools.product 的进阶用法

```python
import itertools

# 不同序列的笛卡尔积
print(list(itertools.product(range(3), range(2), range(2))))
# [(0, 0, 0), (0, 0, 1), (0, 1, 0), ...]
```

## 实际应用场景

### 1. 处理大文件

```python
def process_large_file(filepath):
    with open(filepath) as f:
        lines = itertools.islice(f, 0, 1000)  # 只处理前 1000 行
        for line in lines:
            process(line)
```

### 2. 无限重试

```python
def retry_operation(operation, max_attempts=3):
    attempt = itertools.count(1)
    for attempt_num in itertools.islice(attempt, 1, max_attempts + 1):
        try:
            return operation()
        except Exception as e:
            print(f"Attempt {attempt_num} failed: {e}")
    raise Exception("All attempts failed")
```

### 3. 轮询

```python
def poll_until_success(condition_func, max_attempts=10):
    attempts = itertools.count()
    for i in itertools.islice(attempts, 1, max_attempts + 1):
        if condition_func():
            return True
        print(f"Attempt {i} failed, retrying...")
    return False
```

## itertools 性能优势

`itertools` 使用 C 实现，比纯 Python 实现快得多：

```python
import timeit

# 列表推导式
list_comp = timeit.timeit(
    '[x * 2 for x in range(1000000)]',
    number=100
)

# itertools 方式
itertools_way = timeit.timeit(
    'list(map(lambda x: x * 2, range(1000000)))',
    number=100
)

print(f"列表推导式：{list_comp:.4f} 秒")
print(f"itertools: {itertools_way:.4f} 秒")
```

## 总结

`itertools` 模块提供了强大的迭代器工具，用于：
- 创建无限迭代器
- 连接、切片、分组迭代器
- 组合、排列、笛卡尔积
- 累积运算

使用 `itertools` 可以编写更简洁、高效的代码。
