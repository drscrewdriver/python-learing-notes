# 45_asyncio_module.py - asyncio 模块入门示例

# asyncio 基础
import asyncio

# 简单异步函数
async def fetch_data(name):
    print(f"Fetching {name}...")
    await asyncio.sleep(1)
    print(f"Fetched {name}")
    return name

async def main():
    tasks = [fetch_data(f"Data {i}") for i in range(3)]
    results = await asyncio.gather(*tasks)
    print(f"Results: {results}")

asyncio.run(main())

# 异步迭代器
class AsyncCounter:
    def __init__(self, start, end):
        self.current = start
        self.end = end
    
    def __aiter__(self):
        return self
    
    async def __anext__(self):
        if self.current >= self.end:
            raise StopAsyncIteration
        value = self.current
        self.current += 1
        await asyncio.sleep(0.1)
        return value

async def main():
    counter = AsyncCounter(1, 5)
    async for value in counter:
        print(value)

asyncio.run(main())

# 异步上下文管理器
class AsyncResource:
    def __init__(self, name):
        self.name = name
    
    async def __aenter__(self):
        print(f"Acquiring {self.name}")
        await asyncio.sleep(0.1)
        return self
    
    async def __aexit__(self, exc_type, exc_val, exc_tb):
        print(f"Releasing {self.name}")

async def main():
    async with AsyncResource("resource") as resource:
        print(f"Using {resource.name}")
        await asyncio.sleep(0.1)
    print("Resource released")

asyncio.run(main())

print("asyncio 模块入门示例完成")
