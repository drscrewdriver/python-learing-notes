# 12_scope_and_namespace.py - 作用域与命名空间示例

# 局部变量
def greet():
    message = "Hello"
    return message

print(greet())  # "Hello"
# print(message)  # NameError

# 全局变量
global_var = "Global"

def show_global():
    print(global_var)

show_global()

# 使用 global 关键字
def modify_global():
    global global_var
    global_var = "Modified"

modify_global()
print(global_var)  # "Modified"

# 使用 nonlocal 关键字
def outer():
    count = 0
    def inner():
        nonlocal count
        count += 1
        return count
    return inner

counter = outer()
print(counter())  # 1
print(counter())  # 2
print(counter())  # 3

# 命名空间
def create_namespaces():
    ns1 = {"a": 1, "b": 2}
    ns2 = {"c": 3, "d": 4}
    return ns1, ns2

ns1, ns2 = create_namespaces()
print(ns1)
print(ns2)

print("作用域与命名空间示例完成")
