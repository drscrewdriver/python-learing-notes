# 模式匹配高级用法

## 序列模式

```python
# 列表模式
match point:
    case [x, y]:
        print(f"Point: ({x}, {y})")

# 元组模式
match coord:
    case (x, y):
        print(f"Coord: ({x}, {y})")
```

## 字典模式

```python
# 字典模式
match config:
    case {"host": host, "port": port}:
        print(f"Host: {host}, Port: {port}")
```

## 实际应用场景

### 1. 数据结构解构

```python
match user:
    case User(name=name, age=age):
        print(f"{name} is {age} years old")
```

## 总结

模式匹配使数据结构解构更直观。
