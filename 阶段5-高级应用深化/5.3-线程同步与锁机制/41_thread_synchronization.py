# 41_thread_synchronization.py - 线程同步与锁机制示例

# 线程锁
import threading
import time

lock = threading.Lock()
counter = 0

def increment():
    global counter
    for _ in range(100000):
        with lock:
            counter += 1

threads = []
for _ in range(5):
    t = threading.Thread(target=increment)
    threads.append(t)
    t.start()

for t in threads:
    t.join()

print(f"Final counter with Lock: {counter}")

# 信号量
semaphore = threading.Semaphore(3)

def access_resource():
    with semaphore:
        print("Accessing resource")
        time.sleep(0.5)
    print("Resource released")

for _ in range(10):
    threading.Thread(target=access_resource).start()

# 条件变量
condition = threading.Condition()

def producer():
    with condition:
        condition.wait()
        print("Producing data")

def consumer():
    with condition:
        print("Consuming data")
        condition.notify()

p = threading.Thread(target=producer)
c = threading.Thread(target=consumer)
p.start()
c.start()
p.join()
c.join()

# 读写锁模拟
class SimpleRLock:
    def __init__(self):
        self._lock = threading.RLock()
    
    def acquire(self, blocking=True, timeout=-1):
        return self._lock.acquire(blocking, timeout)
    
    def release(self):
        self._lock.release()

print("线程同步与锁机制示例完成")
