# 14_pattern_matching.py - 模式匹配示例

# 序列模式
match point:
    case [x, y]:
        print(f"Point: ({x}, {y})")

match coord:
    case (x, y):
        print(f"Coord: ({x}, {y})")

# 字典模式
match config:
    case {"host": host, "port": port}:
        print(f"Host: {host}, Port: {port}")

# 数据结构解构
match user:
    case User(name=name, age=age):
        print(f"{name} is {age} years old")

print("模式匹配示例完成")
