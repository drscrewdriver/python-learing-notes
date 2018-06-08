# 40_thread_basics.py - 线程基础示例

# 线程基础
import threading
import time

# 创建线程
def worker(name, delay):
    print(f"Thread {name} started")
    time.sleep(delay)
    print(f"Thread {name} completed")

threads = []
for i in range(3):
    t = threading.Thread(target=worker, args=(f"Thread-{i}", 1))
    threads.append(t)
    t.start()

for t in threads:
    t.join()

# 线程锁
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

print(f"Final counter: {counter}")

# 线程事件
event = threading.Event()

def wait_for_signal():
    event.wait()
    print("Event received!")

t = threading.Thread(target=wait_for_signal)
t.start()

time.sleep(1)
event.set()

print("线程基础示例完成")
