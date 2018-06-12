# 性能分析工具

## cProfile

cProfile 是 Python 的标准性能分析工具：

```python
import cProfile
import pstats

def fibonacci(n):
    if n < 2:
        return n
    return fibonacci(n-1) + fibonacci(n-2)

pr = cProfile.Profile()
pr.enable()
result = fibonacci(30)
pr.disable()

s = pstats.Stats(pr)
s.sort_stats('cumulative')
s.print_stats(10)
```

## line_profiler

行级性能分析：

```python
from line_profiler import LineProfiler

def test_function(x, y):
    result = x + y
    return result

lp = LineProfiler()
lp.add_function(test_function)
lp.run_callers(test_function(1, 2))
```

## memory_profiler

内存使用分析：

```python
from memory_profiler import profile

@profile
def function():
    a = [1] * (10**6)
    return sum(a)

function()
```

## timeit

时间测量：

```python
import timeit

# 测量简单操作
print(timeit.timeit('x = x + 1', number=1000000))

# 测量函数
def my_function():
    return sum(range(1000))

print(timeit.timeit(my_function, number=10000))
```

## 总结

性能分析工具是优化代码的重要手段。
