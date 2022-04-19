# 54_task_exception.py - Task 示例

import asyncio
from asyncio import Task

async def main():
    task1 = asyncio.create_task(fetch_data())
    task2 = asyncio.create_task(fetch_more_data())
    
    try:
        results = await asyncio.gather(task1, task2)
    except asyncio.CancelledError:
        print("Tasks cancelled")

async def cancel_task():
    task = asyncio.create_task(long_running_task())
    
    try:
        await task
    except asyncio.CancelledError:
        print("Task cancelled")

print("Task 示例完成")
