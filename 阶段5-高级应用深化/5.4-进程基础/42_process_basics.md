# 进程基础

## 进程 vs 线程

- **进程**：操作系统资源分配的基本单位，有独立的内存空间
- **线程**：进程内的执行单元，共享进程的内存空间

## 创建进程

```python
from multiprocessing import Process, cpu_count

def worker(name, args):
    print(f"Process {name} started with args {args}")

if __name__ == '__main__':
    processes = []
    for i in range(cpu_count()):
        p = Process(target=worker, args=(f"Worker-{i}", (1, 2, 3)))
        processes.append(p)
        p.start()
    
    for p in processes:
        p.join()
```

## 进程间通信（IPC）

### 管道（Pipe）

```python
from multiprocessing import Pipe, Process

def worker(conn):
    conn.send("Hello from child")
    conn.close()

if __name__ == '__main__':
    parent, child = Pipe()
    p = Process(target=worker, args=(child,))
    p.start()
    
    try:
        message = parent.recv()
        print(message)
    finally:
        parent.close()
        p.join()
```

### 队列（Queue）

```python
from multiprocessing import Process, Queue

def producer(q):
    for i in range(5):
        q.put(i)
    q.put(None)  # 结束信号

def consumer(q):
    while True:
        item = q.get()
        if item is None:
            break
        print(f"Received {item}")

if __name__ == '__main__':
    q = Queue()
    p1 = Process(target=producer, args=(q,))
    p2 = Process(target=consumer, args=(q,))
    
    p1.start()
    p2.start()
    
    p1.join()
    p2.join()
```

### 共享内存（SharedMemory）

```python
from multiprocessing import SharedMemory, Process

def worker(name, sm):
    sm[0] += 1
    print(f"Process {name}: value = {sm[0]}")

if __name__ == '__main__':
    shared_memory = SharedMemory(create=True, size=1024)
    # 使用 ctypes 访问共享内存
    from ctypes import cast, POINTER
    c_array = cast(shared_memory.buf, POINTER('c'))
    
    p1 = Process(target=worker, args=("P1", shared_memory))
    p2 = Process(target=worker, args=("P2", shared_memory))
    
    p1.start()
    p2.start()
    
    p1.join()
    p2.join()
    
    shared_memory.close()
```

## 进程池

```python
from multiprocessing import Pool

def cpu_bound(x):
    total = 0
    for i in range(1000000):
        total += i * i
    return total

if __name__ == '__main__':
    with Pool(4) as pool:
        results = pool.map(cpu_bound, range(8))
        print(sum(results))
```

## 进程与线程对比

| 特性 | 进程 | 线程 |
|------|------|------|
| 内存隔离 | 是 | 否 |
| 创建开销 | 大 | 小 |
| 通信方式 | IPC | 共享内存 |
| 适合场景 | CPU 密集型 | I/O 密集型 |

## 实际应用场景

### 1. CPU 密集型计算

```python
from multiprocessing import Pool

def compute(n):
    total = 0
    for i in range(1000000):
        total += i * i
    return total

if __name__ == '__main__':
    with Pool() as pool:
        results = pool.map(compute, range(4))
```

### 2. 文件处理

```python
from multiprocessing import Pool

def process_file(filepath):
    with open(filepath) as f:
        return f.read()

if __name__ == '__main__':
    with Pool() as pool:
        results = pool.map(process_file, ['file1.txt', 'file2.txt'])
```

## 总结

进程适合 CPU 密集型任务，通过多进程可以充分利用多核 CPU 的性能。
