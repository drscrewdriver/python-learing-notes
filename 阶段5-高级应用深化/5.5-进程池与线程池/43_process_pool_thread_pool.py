# 43_process_pool_thread_pool.py - 进程池与线程池示例

# 进程池示例
from multiprocessing import Pool, cpu_count

def process_task(x):
    return x * x

if __name__ == '__main__':
    with Pool(processes=4) as pool:
        results = pool.map(process_task, range(8))
        print(f"Results: {results}")

# 线程池示例
from concurrent.futures import ThreadPoolExecutor, as_completed

def fetch_url(url):
    import time
    time.sleep(1)
    return f"Fetched {url}"

urls = [f'http://example.com/{i}' for i in range(10)]

with ThreadPoolExecutor(max_workers=5) as executor:
    future_to_url = {executor.submit(fetch_url, url): url for url in urls}
    for future in as_completed(future_to_url):
        url = future_to_url[future]
        try:
            print(f"{url}: {future.result()}")
        except Exception as e:
            print(f"{url} generated an exception: {e}")

print("进程池与线程池示例完成")
