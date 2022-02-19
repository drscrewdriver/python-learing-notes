# match-case 语句基础

## 什么是 match-case

match-case 是 Python 3.10 引入的新模式匹配语法：

```python
# 传统写法
status = "active"
if status == "active":
    action = "allow"
elif status == "pending":
    action = "wait"
else:
    action = "reject"

# match-case 语法
match status:
    case "active":
        action = "allow"
    case "pending":
        action = "wait"
    case _:
        action = "reject"
```

## 实际应用场景

### 1. 状态机

```python
match state:
    case "idle":
        # 处理空闲状态
    case "running":
        # 处理运行状态
    case "error":
        # 处理错误状态
```

## 总结

match-case 使模式匹配更直观，特别是在处理复杂状态时。
