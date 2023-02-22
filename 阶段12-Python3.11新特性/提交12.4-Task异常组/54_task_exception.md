# Task 和异常组

## 什么是 Task

Task 是 Python 3.11 引入的新类型，用于表示可取消的异步任务：

```python
import asyncio
from asyncio import Task

async def main():
    task1 = asyncio.create_task(fetch_data())
    task2 = asyncio.create_task(fetch_more_data())
    
    try:
        results = await asyncio.gather(task1, task2)
    except asyncio.CancelledError:
        print("Tasks cancelled")
```

## 实际应用场景

### 1. 取消任务

```python
async def main():
    task = asyncio.create_task(long_running_task())
    
    try:
        await task
    except asyncio.CancelledError:
        print("Task cancelled")
```

## 总结

Task 使异步任务管理更清晰，支持取消和超时。
