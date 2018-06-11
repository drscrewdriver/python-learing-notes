# 44_coroutine_basics.py - 协程基础概念示例

# 协程基础
import asyncio

# 简单协程
async def fetch_data():
    print("Fetching data...")
    await asyncio.sleep(1)
    print("Data fetched!")
    return "data"

async def main():
    result = await fetch_data()
    print(f"Result: {result}")

asyncio.run(main())

# 多个协程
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

print("协程基础概念示例完成")
