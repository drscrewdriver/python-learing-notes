# 线程同步与锁机制

## 锁（Lock）

锁用于保护临界区，确保同一时刻只有一个线程访问共享资源：

```python
import threading

lock = threading.Lock()
counter = 0

def increment():
    global counter
    for _ in range(100000):
        with lock:
            counter += 1

threads = []
for _ in range(10):
    t = threading.Thread(target=increment)
    threads.append(t)
    t.start()

for t in threads:
    t.join()

print(counter)  # 1000000（如果没有锁会是错误的）
```

## RLock（可重入锁）

RLock 允许同一线程多次获取锁：

```python
import threading

lock = threading.RLock()

def worker():
    with lock:
        print("First entry")
        with lock:  # 同一线程可以再次获取锁
            print("Second entry")

t = threading.Thread(target=worker)
t.start()
t.join()
```

## Semaphore（信号量）

信号量控制同时访问资源的线程数量：

```python
import threading

semaphore = threading.Semaphore(3)  # 允许 3 个线程同时访问

def worker():
    with semaphore:
        print("In critical section")

threads = []
for _ in range(10):
    t = threading.Thread(target=worker)
    threads.append(t)
    t.start()

for t in threads:
    t.join()
```

## Condition（条件变量）

条件变量用于线程间的同步：

```python
import threading

condition = threading.Condition()

def producer():
    with condition:
        condition.wait()  # 等待通知
        print("Produced item")
        condition.notify_all()  # 通知消费者

def consumer():
    with condition:
        condition.wait()  # 等待通知
        print("Consumed item")

producer_thread = threading.Thread(target=producer)
consumer_thread = threading.Thread(target=consumer)

producer_thread.start()
consumer_thread.start()

producer_thread.join()
consumer_thread.join()
```

## Event（事件）

事件用于线程间的简单同步：

```python
import threading

event = threading.Event()

def producer():
    print("Producing")
    event.set()  # 设置事件
    print("Production complete")

def consumer():
    event.wait()  # 等待事件
    print("Consuming")

producer_thread = threading.Thread(target=producer)
consumer_thread = threading.Thread(target=consumer)

producer_thread.start()
consumer_thread.start()

producer_thread.join()
consumer_thread.join()
```

## Barrier（屏障）

屏障用于多个线程在特定点同步：

```python
import threading

barrier = threading.Barrier(3)  # 3 个线程

def worker(iteration):
    print(f"Thread {threading.current_thread().name} waiting")
    barrier.wait()  # 等待其他线程
    print(f"Thread {threading.current_thread().name} continuing")

threads = []
for i in range(3):
    t = threading.Thread(target=worker, args=(i,), name=f"Thread-{i}")
    threads.append(t)
    t.start()

for t in threads:
    t.join()
```

## Queue（队列）

队列是线程安全的，用于生产者 - 消费者模式：

```python
import threading
from queue import Queue

queue = Queue(maxsize=3)

def producer():
    for i in range(5):
        queue.put(i)
        print(f"Produced {i}")

def consumer():
    while True:
        try:
            item = queue.get(timeout=1)
            print(f"Consumed {item}")
            queue.task_done()
        except:
            break

producer_thread = threading.Thread(target=producer)
consumer_thread = threading.Thread(target=consumer)

producer_thread.start()
consumer_thread.start()

producer_thread.join()
consumer_thread.join()
```

## 总结

| 同步机制 | 用途 |
|----------|------|
| Lock | 互斥访问共享资源 |
| RLock | 可重入的锁 |
| Semaphore | 控制并发访问数量 |
| Condition | 线程间同步与通知 |
| Event | 简单的事件通知 |
| Barrier | 多线程同步点 |
| Queue | 线程安全的队列 |

线程同步是保证多线程程序正确性的关键。
