# 11_function_parameters.py - 函数参数与返回值示例

# 位置参数
def greet(name, age):
    return f"{name} is {age} years old"

print(greet("Alice", 25))

# 关键字参数
def describe(person, city, hobby):
    return f"{person} from {city} likes {hobby}"

print(describe("Bob", "Beijing", "coding"))

# 默认参数
def introduce(name, age=20, city="Unknown"):
    return f"{name} is {age} years old from {city}"

print(introduce("Alice"))
print(introduce("Alice", 25, "Beijing"))

# 可变位置参数
def sum_all(*args):
    total = 0
    for num in args:
        total += num
    return total

print(sum_all(1, 2, 3, 4, 5))

# 可变关键字参数
def print_info(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}")

print_info(name="Alice", age=25, city="Beijing")

# 混合参数
def flexible_func(required, optional1, default1="default", *args, **kwargs):
    return f"{required}, {optional1}, {default1}, {args}, {kwargs}"

print(flexible_func("A", "B", "C", "D", "E", F="F", G="G"))

# 返回多个值
def get_person():
    return "Alice", 25, "Beijing"

name, age, city = get_person()
print(f"{name} is {age} years old from {city}")

print("函数参数与返回值示例完成")
