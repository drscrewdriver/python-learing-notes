# 47_performance_analysis.py - 性能分析工具示例

# 使用 cProfile 进行性能分析
import cProfile
import pstats
import io

def compute_sum(n):
    total = 0
    for i in range(n):
        total += i ** 2
    return total

# 使用 cProfile 分析
profiler = cProfile.Profile()
profiler.enable()
result = compute_sum(1000000)
profiler.disable()

# 输出性能分析结果
s = io.StringIO()
ps = pstats.Stats(profiler, stream=s)
ps.sort_stats('cumulative')
ps.print_stats(20)
print(s.getvalue())

# 使用 timeit 进行基准测试
import timeit

def simple_loop(n):
    total = 0
    for i in range(n):
        total += i
    return total

print(f"Simple loop (n=1000000): {timeit.timeit('simple_loop(1000000)', globals=globals(), number=3)} seconds")

# 使用 memory_profiler 进行内存分析
# 需要安装：pip install memory-profiler
# from memory_profiler import profile

@profile
def memory_usage():
    data = []
    for i in range(1000000):
        data.append(i ** 2)
    return data

# print(memory_usage())

print("性能分析工具示例完成")
