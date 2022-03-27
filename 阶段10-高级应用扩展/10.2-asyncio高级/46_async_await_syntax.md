# async-await 语法

## async 函数

async 函数返回一个协程对象：

```python
import asyncio

async def fetch_data():
    print("Fetching data")
    await asyncio.sleep(1)
    return "Data"

coro = fetch_data()
print(type(coro))  # <class 'coroutine'>
```

## await 关键字

await 只能在 async 函数中使用：

```python
import asyncio

async def main():
    result = await fetch_data()
    print(result)

asyncio.run(main())
```

## 同步函数 vs 异步函数

```python
# 同步函数
def sync_function():
    return "Sync result"

# 异步函数
async def async_function():
    await asyncio.sleep(1)
    return "Async result"

# 同步调用异步函数会阻塞
result = async_function()  # 返回协程对象
print(result)  # <coroutine object async_function at 0x...>

# 需要 await 来执行
asyncio.run(async_function())
```

## 并发执行

```python
import asyncio

async def fetch(url):
    await asyncio.sleep(1)
    return f"Data from {url}"

async def main():
    # 串行执行（慢）
    urls = [f"https://example{i}.com" for i in range(5)]
    results = []
    for url in urls:
        result = await fetch(url)
        results.append(result)
    
    # 并发执行（快）
    tasks = [fetch(url) for url in urls]
    results = await asyncio.gather(*tasks)

asyncio.run(main())
```

## 异常处理

```python
import asyncio

async def fetch(url):
    await asyncio.sleep(1)
    if url == "https://example.com":
        raise ValueError("Connection failed")
    return f"Data from {url}"

async def main():
    try:
        await fetch("https://example.com")
    except ValueError as e:
        print(f"Error: {e}")

asyncio.run(main())
```

## 总结

async/await 是 Python 异步编程的核心语法。
