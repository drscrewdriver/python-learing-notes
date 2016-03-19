# 08_for_loops.py - for 循环与迭代器示例

# 基本 for 循环
for i in range(5):
    print(i)

# 遍历列表
fruits = ["apple", "banana", "cherry"]
for fruit in fruits:
    print(fruit)

# 遍历字典
person = {"name": "Alice", "age": 25}
for key, value in person.items():
    print(f"{key}: {value}")

# 遍历元组
coordinates = (10, 20, 30)
for coord in coordinates:
    print(coord)

# 嵌套循环
for i in range(3):
    for j in range(2):
        print(f"({i}, {j})")

# enumerate
for index, value in enumerate(["a", "b", "c"]):
    print(f"{index}: {value}")

# zip
names = ["Alice", "Bob"]
ages = [25, 30]
for name, age in zip(names, ages):
    print(f"{name} is {age} years old")

print("for 循环与迭代器示例完成")
