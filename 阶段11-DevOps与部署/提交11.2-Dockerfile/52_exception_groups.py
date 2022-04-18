# 52_exception_groups.py - 异常组示例

# 传统错误处理
try:
    func1()
    func2()
except Exception as e:
    print(f"Error: {e}")

# 异常组处理
from exceptiongroup import BaseExceptionGroup

try:
    func1()
    func2()
except BaseExceptionGroup as e:
    for exc in e.exceptions:
        print(f"Error: {exc}")

# 批量操作示例
from exceptiongroup import BaseExceptionGroup

def process_items(items):
    errors = []
    for item in items:
        try:
            process_item(item)
        except Exception as e:
            errors.append(e)
    if errors:
        raise BaseExceptionGroup("Processing errors", errors)

print("异常组示例完成")
