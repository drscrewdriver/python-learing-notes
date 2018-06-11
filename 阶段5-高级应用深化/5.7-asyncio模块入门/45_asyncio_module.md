# asyncio 模块入门

## asyncio 基础

asyncio 是 Python 的异步 IO 框架：

```python
import asyncio

async def main():
    print("Hello")
    await asyncio.sleep(1)
    print("World")

asyncio.run(main())
```

## 创建任务

```python
import asyncio

async def fetch(url):
    await asyncio.sleep(1)
    return f"Data from {url}"

async def main():
    # 创建任务
    tasks = [fetch(f"https://example{i}.com") for i in range(5)]
    
    # 并发执行
    results = await asyncio.gather(*tasks)
    print(results)

asyncio.run(main())
```

## 并发执行

### gather

并发执行多个协程：

```python
async def fetch(url):
    await asyncio.sleep(1)
    return f"Data from {url}"

async def main():
    tasks = [fetch(f"https://example{i}.com") for i in range(5)]
    results = await asyncio.gather(*tasks)
    print(results)

asyncio.run(main())
```

### run_in_executor

在线程池或进程池中运行同步代码：

```python
import asyncio
from concurrent.futures import ThreadPoolExecutor

loop = asyncio.get_event_loop()
executor = ThreadPoolExecutor(max_workers=5)

def sync_function():
    return "Sync result"

async def main():
    loop.run_in_executor(executor, sync_function)
    print("Sync function executed")

asyncio.run(main())
```

## 事件循环

```python
import asyncio

async def task(name):
    print(f"{name} started")
    await asyncio.sleep(1)
    print(f"{name} finished")

async def main():
    # 创建任务
    task1 = asyncio.create_task(task("Task 1"))
    task2 = asyncio.create_task(task("Task 2"))
    
    # 等待任务完成
    await task1
    await task2

asyncio.run(main())
```

## 超时控制

```python
import asyncio

async def slow_function():
    await asyncio.sleep(10)
    return "Result"

async def main():
    try:
        result = await asyncio.wait_for(slow_function(), timeout=2)
    except asyncio.TimeoutError:
        print("Timeout!")

asyncio.run(main())
```

## 信号处理

```python
import asyncio
import signal

loop = asyncio.get_event_loop()

async def handle_sigterm():
    print("SIGTERM received")
    await asyncio.sleep(1)
    print("Cleaning up...")

# 注册信号处理
loop.add_signal_handler(signal.SIGTERM, handle_sigterm)

asyncio.run(loop.run_forever())
```

## 总结

asyncio 适合高并发 I/O 场景，如 Web 服务器、API 网关。
