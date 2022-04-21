# 55_performance.py - 性能优化示例

# 使用__slots__减少内存占用
class Point:
    __slots__ = ['x', 'y']
    def __init__(self, x, y):
        self.x = x
        self.y = y

# 使用缓存
from functools import lru_cache

@lru_cache(maxsize=128)
def fibonacci(n):
    if n < 2:
        return n
    return fibonacci(n-1) + fibonacci(n-2)

# 批量操作
data = [1, 2, 3, 4, 5]
result = [x * 2 for x in data]

print("性能优化示例完成")
