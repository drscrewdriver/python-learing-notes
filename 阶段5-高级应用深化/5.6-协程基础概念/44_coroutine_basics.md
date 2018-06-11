# 协程基础概念

## 什么是协程

协程是一种用户态的线程，可以暂停和恢复执行：

```python
# 协程函数
def coroutine():
    print("Coroutine started")
    yield  # 暂停点
    print("Coroutine resumed")

coro = coroutine()
next(coro)  # 启动协程
coro.send(1)
```

## async/await 语法

```python
import asyncio

async def fetch_data():
    print("Fetching data")
    await asyncio.sleep(1)  # 异步等待
    print("Data fetched")
    return "Data"

async def main():
    result = await fetch_data()
    print(result)

asyncio.run(main())
```

## 协程 vs 线程

| 特性 | 协程 | 线程 |
|------|------|------|
| 创建开销 | 极小 | 较小 |
| 切换开销 | 极小 | 较大 |
| 适用场景 | I/O 密集型 | 通用 |
| GIL 限制 | 无（异步） | 有 |

## 异步 IO

```python
import asyncio

async def fetch(url):
    print(f"Fetching {url}")
    await asyncio.sleep(1)  # 非阻塞
    return f"Data from {url}"

async def main():
    # 并发执行
    urls = [f"https://example{i}.com" for i in range(5)]
    tasks = [fetch(url) for url in urls]
    results = await asyncio.gather(*tasks)
    print(results)

asyncio.run(main())
```

## 协程状态

```python
def coroutine():
    print("Start")
    x = yield 1
    print(f"Received: {x}")
    y = yield 2
    print(f"Received: {y}")

coro = coroutine()
print(next(coro))  # Start, 1
print(coro.send("A"))  # Received: A, 2
```

## 总结

协程适合高并发 I/O 场景，如 Web 服务器、API 网关。
