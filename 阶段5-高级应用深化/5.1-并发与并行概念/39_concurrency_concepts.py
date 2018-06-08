# 39_concurrency_concepts.py - 并发与并行概念示例

# 线程基础
import threading

def worker(name, task_id):
    print(f"Worker {name} started, task {task_id}")
    # 模拟工作
    import time
    time.sleep(1)
    print(f"Worker {name} completed, task {task_id}")

threads = []
for i in range(3):
    t = threading.Thread(target=worker, args=(f"Thread-{i}", i))
    threads.append(t)
    t.start()

for t in threads:
    t.join()

print("并发与并行概念示例完成")
