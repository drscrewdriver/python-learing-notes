# 10_functions_basics.py - 函数定义与调用基础示例

# 定义函数
def greet(name):
    return f"Hello, {name}!"

def add(a, b):
    return a + b

# 调用函数
print(greet("Alice"))
print(add(5, 3))

# 默认参数
def introduce(name, title="Mr.", city="Unknown"):
    return f"{title} {name} from {city}"

print(introduce("Bob"))
print(introduce("Bob", "Dr.", "Beijing"))

# 关键字参数
def describe(person, age, height):
    return f"{person} is {age} years old and {height}m tall"

print(describe("Alice", age=25, height=1.75))

# 可变参数
def sum_numbers(*args):
    total = 0
    for num in args:
        total += num
    return total

print(sum_numbers(1, 2, 3, 4, 5))

# 返回多个值
def get_info():
    name = "Alice"
    age = 25
    return name, age

name, age = get_info()
print(f"{name} is {age} years old")

print("函数定义与调用基础示例完成")
