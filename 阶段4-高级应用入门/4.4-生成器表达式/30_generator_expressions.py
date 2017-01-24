# 30_generator_expressions.py - 生成器表达式示例

# 基本生成器表达式
squares = (x**2 for x in range(5))
print(list(squares))

# 生成器表达式：过滤
evens = (x for x in range(20) if x % 2 == 0)
print(list(evens))

# 生成器表达式：嵌套
pairs = ((x, y) for x in range(3) for y in range(x, 3))
print(list(pairs))

# 生成器表达式：内存效率
def process_large_data():
    return (line.strip() for line in open('large_file.txt'))

# 生成器表达式：组合
def combine_generators():
    return (f"{x}-{y}" for x in range(3) for y in range(x, 3))

print(list(combine_generators()))

print("生成器表达式示例完成")
