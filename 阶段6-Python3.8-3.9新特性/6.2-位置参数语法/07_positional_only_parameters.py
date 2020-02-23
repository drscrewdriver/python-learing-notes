# 07_positional_only_parameters.py - 位置参数语法示例

# 位置参数语法基础
def greet(name, /):
    """只能作为位置参数传递"""
    return f"Hello, {name}"

# 正确
print(greet("Alice"))

# 错误
# print(greet(name="Alice"))  # TypeError

# 混合参数类型
def process(a, b, /, c, d, *, e, f):
    # a, b: 位置或关键字参数
    # c, d: 位置参数
    # e, f: 关键字参数
    pass

# API 接口定义
def create_user(name, email, /, password):
    """
    创建用户
    name, email: 必需的位置参数
    password: 位置参数
    """
    pass

# 配置函数
def configure(host, port, /, timeout=30, retries=3):
    """
    host, port: 必需的位置参数
    timeout, retries: 可选的位置参数
    """
    pass

# 与 *args/**kwargs 的区别
# 传统写法
def func1(a, b, *args, **kwargs):
    pass

# 位置参数语法
def func2(a, b, /, *args, **kwargs):
    pass

print("位置参数语法示例完成")
