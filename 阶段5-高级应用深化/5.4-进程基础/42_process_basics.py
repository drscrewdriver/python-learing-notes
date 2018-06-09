# 42_process_basics.py - 进程基础示例

# 进程基础
import multiprocessing
import os

def worker(task_id):
    pid = os.getpid()
    print(f"Worker {task_id} started with PID {pid}")
    # 模拟工作
    import time
    time.sleep(1)
    print(f"Worker {task_id} completed with PID {pid}")

# 创建进程
processes = []
for i in range(3):
    p = multiprocessing.Process(target=worker, args=(i,))
    processes.append(p)
    p.start()

# 等待进程完成
for p in processes:
    p.join()

print("进程基础示例完成")
