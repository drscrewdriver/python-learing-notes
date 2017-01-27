# 34_class_decorators.py - 类装饰器示例

# 使用描述符的装饰器
from functools import wraps

def class_property(func):
    @wraps(func)
    def getter(self):
        return func(self)
    return getter

# 类装饰器：添加属性
def add_class_attribute(name, value):
    def decorator(cls):
        cls.name = name
        cls.value = value
        return cls
    return decorator

@add_class_attribute("MyClass", 42)
class MyClass:
    pass

print(MyClass.name)  # MyClass
print(MyClass.value)  # 42

# 类装饰器：添加方法
def add_method(name, func):
    def decorator(cls):
        setattr(cls, name, func)
        return cls
    return decorator

@add_method("special_method", lambda self: "Special!")
class MyClass:
    def regular_method(self):
        return "Regular"

obj = MyClass()
print(obj.regular_method())  # Regular
print(obj.special_method())  # Special!

# 类装饰器：单例模式
def singleton(cls):
    instances = {}
    def get_instance(*args, **kwargs):
        if cls not in instances:
            instances[cls] = cls(*args, **kwargs)
        return instances[cls]
    return get_instance

@singleton
class Database:
    def __init__(self):
        print("Creating new database connection")
        self.data = []

db1 = Database()
db2 = Database()
print(db1 is db2)  # True

print("类装饰器示例完成")
