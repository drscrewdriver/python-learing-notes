# Fine-grained 错误位置

## 什么是细粒度错误位置

Python 3.11 改进了错误位置显示，提供更精确的行号和列号：

```python
# 传统错误消息
File "example.py", line 10
    x = [1, 2, 3
SyntaxError: invalid syntax

# Python 3.11 错误消息
example.py:5:13
SyntaxError: '[' was never closed
```

## 实际应用场景

### 1. 调试复杂代码

```python
def process(data):
    result = []
    for item in data:
        if item > 10:
            result.append(item * 2)
        else:
            result.append(item)
    return result
```

## 总结

细粒度错误位置使调试更容易，特别是在复杂代码中。
