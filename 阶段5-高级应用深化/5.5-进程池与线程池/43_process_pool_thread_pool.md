# 进程池与线程池

## 线程池（ThreadPoolExecutor）

线程池适合 I/O 密集型任务，如网络请求、文件操作：

```python
from concurrent.futures import ThreadPoolExecutor, as_completed
import time

def fetch_data(url):
    time.sleep(1)  # 模拟网络请求
    return f"Data from {url}"

urls = [f"https://example{i}.com" for i in range(10)]

with ThreadPoolExecutor(max_workers=5) as executor:
    futures = [executor.submit(fetch_data, url) for url in urls]
    results = [future.result() for future in as_completed(futures)]
    print(results)
```

## 进程池（ProcessPoolExecutor）

进程池适合 CPU 密集型任务，如数值计算、图像处理：

```python
from concurrent.futures import ProcessPoolExecutor

def compute(n):
    total = 0
    for i in range(1000000):
        total += i * i
    return total

if __name__ == '__main__':
    with ProcessPoolExecutor(max_workers=4) as executor:
        results = list(executor.map(compute, range(8)))
        print(sum(results))
```

## 线程池参数

| 参数 | 说明 |
|------|------|
| `max_workers` | 最大线程数，默认 `min(32, os.cpu_count() + 4)` |
| `thread_name_prefix` | 线程名前缀 |

## 进程池参数

| 参数 | 说明 |
|------|------|
| `max_workers` | 最大进程数，默认 `os.cpu_count()` |
| `initializer` | 初始化函数，每个 worker 执行一次 |
| `initargs` | 初始化函数的参数 |

## 线程池高级用法

### 1. 带超时的提交

```python
from concurrent.futures import ThreadPoolExecutor, TimeoutError

def task(n):
    time.sleep(1)
    return n * n

with ThreadPoolExecutor(max_workers=5) as executor:
    future = executor.submit(task, 10)
    try:
        result = future.result(timeout=2)
        print(result)
    except TimeoutError:
        print("Task timed out")
```

### 2. 取消任务

```python
from concurrent.futures import ThreadPoolExecutor

def task(n):
    time.sleep(5)
    return n * n

with ThreadPoolExecutor(max_workers=5) as executor:
    future = executor.submit(task, 10)
    future.cancel()  # 取消任务
    if future.cancelled():
        print("Task was cancelled")
```

### 3. 回调函数

```python
from concurrent.futures import ThreadPoolExecutor

def task(n):
    time.sleep(1)
    return n * n

def on_done(future):
    print(f"Done: {future.result()}")

with ThreadPoolExecutor(max_workers=5) as executor:
    futures = [executor.submit(task, i) for i in range(5)]
    for future in futures:
        future.add_done_callback(on_done)
```

## 进程池高级用法

### 1. 使用 initializer

```python
from concurrent.futures import ProcessPoolExecutor

def initializer():
    global counter
    counter = 0

def task(n):
    global counter
    counter += 1
    return counter

with ProcessPoolExecutor(max_workers=4, initializer=initializer) as executor:
    results = list(executor.map(task, range(8)))
    print(results)
```

### 2. 映射与迭代

```python
from concurrent.futures import ProcessPoolExecutor

def process(item):
    return item * 2

with ProcessPoolExecutor(max_workers=4) as executor:
    # 映射
    results = executor.map(process, range(8))
    
    # 迭代
    for result in results:
        print(result)
```

## 线程池 vs 进程池

| 特性 | 线程池 | 进程池 |
|------|--------|--------|
| 适用场景 | I/O 密集型 | CPU 密集型 |
| 内存开销 | 小 | 大 |
| 通信方式 | 共享内存 | 进程间通信 |
| GIL 限制 | 是 | 否 |

## 实际应用场景

### 1. Web 爬虫

```python
from concurrent.futures import ThreadPoolExecutor
import requests

def fetch_url(url):
    try:
        response = requests.get(url, timeout=5)
        return response.text
    except Exception as e:
        return f"Error: {e}"

def crawl(urls):
    with ThreadPoolExecutor(max_workers=10) as executor:
        results = list(executor.map(fetch_url, urls))
    return results
```

### 2. 批量数据处理

```python
from concurrent.futures import ProcessPoolExecutor

def process_image(filepath):
    # 图像处理
    return f"Processed {filepath}"

def batch_process(image_paths):
    with ProcessPoolExecutor(max_workers=4) as executor:
        results = list(executor.map(process_image, image_paths))
    return results
```

## 总结

- 线程池：I/O 密集型，适合网络请求、文件操作
- 进程池：CPU 密集型，适合数值计算、图像处理
- 选择合适的工作线程/进程数很重要
