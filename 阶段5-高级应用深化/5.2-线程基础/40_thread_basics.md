# 线程基础

## 线程基础概念

线程是进程内的执行单元，多个线程可以共享进程的内存空间：

```python
import threading

# 创建线程
thread = threading.Thread(target=my_function, args=(arg1, arg2))

# 启动线程
thread.start()

# 等待线程结束
thread.join()

def my_function(arg1, arg2):
    print(f"Working with {arg1} and {arg2}")
```

## 线程属性

```python
import threading

t = threading.Thread(target=my_function, args=(1, 2))

# 设置线程名
t.name = "Worker-1"

# 设置守护线程（程序退出时自动销毁）
t.daemon = True

# 获取线程状态
print(t.is_alive())  # False

# 获取线程 ID
print(t.ident)
```

## 线程局部存储

```python
import threading

# 创建局部存储
local_storage = threading.local()

def worker(name):
    # 每个线程有独立的属性
    local_storage.name = name
    print(f"Thread {name}: {local_storage.name}")

threads = []
for i in range(3):
    t = threading.Thread(target=worker, args=(f"Worker-{i}",))
    threads.append(t)
    t.start()

for t in threads:
    t.join()
```

## 线程同步基础

### Lock（锁）

```python
import threading

lock = threading.Lock()

def worker():
    with lock:
        # 临界区
        print("Critical section")

threads = []
for _ in range(5):
    t = threading.Thread(target=worker)
    threads.append(t)
    t.start()

for t in threads:
    t.join()
```

### RLock（可重入锁）

```python
import threading

lock = threading.RLock()

def worker():
    with lock:
        print("First entry")
        with lock:  # 可以再次获取锁
            print("Second entry")
```

## 线程安全的数据结构

```python
from threading import Lock
from collections import deque

# 线程安全的队列
queue = deque()
queue_lock = Lock()

def producer():
    with queue_lock:
        queue.append(1)

def consumer():
    with queue_lock:
        if queue:
            item = queue.popleft()
```

## 线程池

```python
from concurrent.futures import ThreadPoolExecutor

def task(n):
    import time
    time.sleep(1)
    return n * n

with ThreadPoolExecutor(max_workers=5) as executor:
    futures = [executor.submit(task, i) for i in range(10)]
    results = [f.result() for f in futures]
    print(results)
```

## 实际应用场景

### 1. Web 服务器线程池

```python
from concurrent.futures import ThreadPoolExecutor
import time

class WebServer:
    def __init__(self, max_workers=10):
        self.executor = ThreadPoolExecutor(max_workers=max_workers)
    
    def handle_request(self, request):
        future = self.executor.submit(self._process_request, request)
        return future.result()
    
    def _process_request(self, request):
        time.sleep(0.1)  # 模拟处理
        return f"Response to {request}"

server = WebServer()
```

## 总结

| 特性 | 说明 |
|------|------|
| 线程 | 进程内的执行单元 |
| 共享内存 | 线程间共享进程内存 |
| 锁 | 保证线程安全 |
| 线程池 | 复用线程资源 |

线程适合 I/O 密集型任务，CPU 密集型任务应使用多进程。
