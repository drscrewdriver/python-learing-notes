# 28_generator_functions.py - 生成器函数示例

# 基本生成器函数
def count_up_to(max):
    count = 1
    while count <= max:
        yield count
        count += 1

for i in count_up_to(5):
    print(i)

# 生成器函数示例：斐波那契数列
def fibonacci(n):
    a, b = 0, 1
    for _ in range(n):
        yield a
        a, b = b, a + b

print(list(fibonacci(10)))

# 生成器函数示例：延迟计算
def read_large_file(file_path):
    with open(file_path, 'r') as f:
        for line in f:
            yield line

# 生成器函数示例：文件迭代器
def file_line_iterator(file_path):
    with open(file_path, 'r') as f:
        for line in f:
            yield line.strip()

print("生成器函数示例完成")
