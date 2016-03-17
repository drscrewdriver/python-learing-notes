# 01_python_introduction.py - Python 简介示例

# Python 基本语法
name = "Alice"
age = 25
height = 1.75
is_student = True

# 字符串操作
message = f"Hello, {name}! You are {age} years old."
print(message)

# 列表操作
numbers = [1, 2, 3, 4, 5]
squares = [x**2 for x in numbers]
print(squares)

# 字典操作
person = {
    "name": name,
    "age": age,
    "hobbies": ["reading", "coding", "music"]
}
print(f"{person['name']}'s hobbies: {', '.join(person['hobbies'])}")

print("Python 简介示例完成")
