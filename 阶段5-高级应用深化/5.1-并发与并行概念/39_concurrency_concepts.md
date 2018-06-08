# 并发与并行概念

## 并发 vs 并行

- **并发（Concurrency）**：在同一时间内处理多个任务（时间片轮转）
- **并行（Parallelism）**：在同一时刻处理多个任务（多核 CPU）

## 并发模型

### 1. 多线程（Thread）

适合 I/O 密集型任务：

```python
import threading

def task(name):
    print(f"{name} is running")

threads = []
for i in range(5):
    t = threading.Thread(target=task, args=(f"Thread-{i}",))
    threads.append(t)
    t.start()

for t in threads:
    t.join()
```

### 2. 多进程（Process）

适合 CPU 密集型任务：

```python
from multiprocessing import Process

def task(name):
    print(f"{name} is running")

processes = []
for i in range(5):
    p = Process(target=task, args=(f"Process-{i}",))
    processes.append(p)
    p.start()

for p in processes:
    p.join()
```

### 3. 协程（Coroutine）

适合高并发 I/O 任务：

```python
import asyncio

async def task(name):
    print(f"{name} is running")
    await asyncio.sleep(1)
    print(f"{name} is done")

async def main():
    tasks = [task(f"Task-{i}") for i in range(5)]
    await asyncio.gather(*tasks)

asyncio.run(main())
```

## GIL（全局解释器锁）

Python 的 GIL 限制了同一时刻只有一个线程执行 Python 字节码：

- **多线程**：受 GIL 限制，不适合 CPU 密集型任务
- **多进程**：每个进程有自己的 GIL，适合 CPU 密集型任务
- **协程**：不受 GIL 限制，适合 I/O 密集型任务

## 线程池与进程池

### concurrent.futures.ThreadPoolExecutor

```python
from concurrent.futures import ThreadPoolExecutor, as_completed

def task(n):
    import time
    time.sleep(1)
    return n * n

with ThreadPoolExecutor(max_workers=5) as executor:
    futures = [executor.submit(task, i) for i in range(10)]
    results = [future.result() for future in as_completed(futures)]
    print(results)
```

### concurrent.futures.ProcessPoolExecutor

```python
from concurrent.futures import ProcessPoolExecutor

def cpu_task(n):
    total = 0
    for i in range(1000000):
        total += i * i
    return total

with ProcessPoolExecutor(max_workers=4) as executor:
    futures = [executor.submit(cpu_task, i) for i in range(4)]
    results = [future.result() for future in futures]
    print(sum(results))
```

## 异步编程

### asyncio

```python
import asyncio

async def fetch_data(url):
    await asyncio.sleep(1)  # 模拟网络请求
    return f"Data from {url}"

async def main():
    tasks = [fetch_data(f"https://example{i}.com") for i in range(5)]
    results = await asyncio.gather(*tasks)
    print(results)

asyncio.run(main())
```

## 总结

| 模型 | 适用场景 | 示例 |
|------|----------|------|
| 多线程 | I/O 密集型 | 网络请求、文件操作 |
| 多进程 | CPU 密集型 | 数值计算、图像处理 |
| 协程 | 高并发 I/O | Web 服务器、API 网关 |

理解并发与并行的区别对于选择合适的技术栈至关重要。
