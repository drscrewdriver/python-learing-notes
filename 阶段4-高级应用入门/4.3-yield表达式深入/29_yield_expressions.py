# 29_yield_expressions.py - yield 表达式示例

# yield 表达式示例
def squares(n):
    for i in range(n):
        yield i ** 2

print(list(squares(5)))

# yield 表达式：组合生成器
def even_numbers(n):
    for i in range(n):
        if i % 2 == 0:
            yield i

print(list(even_numbers(10)))

# yield 表达式：过滤
def filter_positive(numbers):
    for num in numbers:
        if num > 0:
            yield num

print(list(filter_positive([-1, 2, -3, 4, -5, 6])))

# yield 表达式：yield from
def count_up_to(max):
    count = 1
    while count < max:
        yield count
        count += 1

def countdown(n):
    while n > 0:
        yield n
        n -= 1
    yield from count_up_to(3)
    yield 0

print(list(countdown(3)))

print("yield 表达式示例完成")
