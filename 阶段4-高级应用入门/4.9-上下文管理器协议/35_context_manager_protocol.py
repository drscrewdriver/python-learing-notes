# 35_context_manager_protocol.py - 上下文管理器协议示例

# 使用 with 语句
with open('file.txt', 'r') as f:
    content = f.read()

# 自定义上下文管理器类
class Timer:
    def __enter__(self):
        import time
        self.start = time.time()
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        import time
        end = time.time()
        print(f"Elapsed time: {end - self.start:.2f} seconds")
        return False

with Timer() as timer:
    # 模拟耗时操作
    import time
    time.sleep(1)
print("Timer 示例完成")

# 使用类作为上下文管理器
class SaveFile:
    def __init__(self, filename):
        self.filename = filename
        self.file = None
    
    def __enter__(self):
        self.file = open(self.filename, 'w')
        return self.file
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        if self.file:
            self.file.close()
        if exc_type is None:
            print("File saved successfully")
        else:
            print(f"Error saving file: {exc_val}")
        return False

with SaveFile('test.txt') as f:
    f.write("Hello, World!")

# 使用生成器作为上下文管理器
def managed_resource():
    resource = open('resource.txt', 'r')
    try:
        yield resource
    finally:
        resource.close()

with managed_resource() as f:
    content = f.read()

print("上下文管理器协议示例完成")
