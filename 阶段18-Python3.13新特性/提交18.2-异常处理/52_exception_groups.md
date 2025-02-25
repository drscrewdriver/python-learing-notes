# 异常组处理机制

## 什么是异常组

异常组（Exception Groups）是 Python 3.11 引入的新特性，使用 `BaseExceptionGroup` 和 `BaseExceptionValue`：

```python
# 传统写法
try:
    func1()
    func2()
except Exception as e:
    print(f"Error: {e}")

# 异常组
try:
    func1()
    func2()
except BaseExceptionGroup as e:
    for exc in e.exceptions:
        print(f"Error: {exc}")
```

## 实际应用场景

### 1. 批量操作

```python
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
```

## 总结

异常组使错误处理更清晰，特别是在批量操作时。
