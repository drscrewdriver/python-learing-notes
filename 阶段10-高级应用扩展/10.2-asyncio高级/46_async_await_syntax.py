# 46_async_await_syntax.py - async-await 语法示例

# async 和 await 基础
import asyncio

async def fetch_data(name):
    print(f"Fetching {name}...")
    await asyncio.sleep(1)
    print(f"Fetched {name}")
    return name

async def main():
    task1 = fetch_data("Data1")
    task2 = fetch_data("Data2")
    
    result1 = await task1
    result2 = await task2
    
    print(f"Results: {result1}, {result2}")

asyncio.run(main())

# 并行执行
async def fetch_report(name):
    print(f"Fetching report {name}...")
    await asyncio.sleep(1)
    print(f"Report {name} fetched!")
    return f"Report {name}"

async def main():
    tasks = [fetch_report(f"Report {i}") for i in range(3)]
    results = await asyncio.gather(*tasks)
    print(f"Results: {results}")

asyncio.run(main())

# 顺序执行
async def fetch_sequential(name):
    print(f"Fetching {name} sequentially...")
    await asyncio.sleep(1)
    print(f"Fetched {name}")
    return name

async def main():
    result1 = await fetch_sequential("Data1")
    result2 = await fetch_sequential("Data2")
    print(f"Results: {result1}, {result2}")

asyncio.run(main())

print("async-await 语法示例完成")
