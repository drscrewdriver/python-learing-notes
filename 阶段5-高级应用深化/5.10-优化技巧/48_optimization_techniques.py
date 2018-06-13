# 48_optimization_techniques.py - 优化技巧示例

# 使用 lru_cache 缓存函数结果
from functools import lru_cache

@lru_cache(maxsize=128)
def fibonacci(n):
    if n < 2:
        return n
    return fibonacci(n-1) + fibonacci(n-2)

print(fibonacci(35))

# 使用 numba 进行 JIT 编译
# 需要安装：pip install numba
# from numba import jit

# @jit(nopython=True)
# def fast_sum(n):
#     total = 0
#     for i in range(n):
#         total += i
#     return total

# print(fast_sum(1000000))

# 使用 Cython 进行 C 扩展
# 需要安装：pip install cython
# from Cython.Build import cythonize
# from distutils.core import setup
# from distutils.extension import Extension

# setup(
#     ext_modules=cythonize("optimization_example.pyx"),
# )

# 使用内置函数代替显式循环
def sum_squares_optimized(n):
    return sum(i ** 2 for i in range(n))

def sum_squares_explicit(n):
    total = 0
    for i in range(n):
        total += i ** 2
    return total

print(f"Optimized: {sum_squares_optimized(1000000)}")
print(f"Explicit: {sum_squares_explicit(1000000)}")

# 使用列表推导式代替生成器表达式（当需要全部结果时）
def create_squares_optimized(n):
    return [i ** 2 for i in range(n)]

def create_squares_generator(n):
    return (i ** 2 for i in range(n))

print(f"List: {create_squares_optimized(5)}")
print(f"Generator: {list(create_squares_generator(5))}")

# 使用 map 和 filter
def square(x):
    return x ** 2

def is_even(x):
    return x % 2 == 0

numbers = range(10)
squares_of_evens = list(map(square, filter(is_even, numbers)))
print(f"Squares of evens: {squares_of_evens}")

print("优化技巧示例完成")
