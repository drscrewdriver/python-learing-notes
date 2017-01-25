# 31_iterator_tools.py - 迭代器工具示例

# itertools 工具示例
import itertools

# 链迭代器
def chain_example():
    items = [1, 2, 3, 4, 5, 6]
    return list(itertools.chain(*[iter(items)] * 2))

print(chain_example())

# 组合迭代器
def group_example():
    items = [1, 1, 2, 2, 3, 3]
    return list(itertools.groupby(items))

print(group_example())

# 取前 N 个元素
def takewhile_example():
    items = [1, 2, 3, 4, 5]
    return list(itertools.takewhile(lambda x: x <= 3, items))

print(takewhile_example())

# 无限迭代器
def count_example():
    return list(itertools.islice(itertools.count(1), 5))

print(count_example())

# 重复元素
def cycle_example():
    return list(itertools.islice(itertools.cycle([1, 2, 3]), 5))

print(cycle_example())

print("迭代器工具示例完成")
