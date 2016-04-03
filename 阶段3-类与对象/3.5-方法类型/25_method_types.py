# 25_method_types.py - 方法类型示例

# 实例方法
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    
    def greet(self):
        return f"Hello, I'm {self.name}"

p = Person("Alice", 25)
print(p.greet())  # 调用实例方法

# 类方法
class Employee:
    _company = "Tech Corp"
    
    def __init__(self, name):
        self.name = name
    
    @classmethod
    def get_company(cls):
        return cls._company

e = Employee("Bob")
print(Employee.get_company())  # 调用类方法

# 静态方法
class MathUtils:
    @staticmethod
    def add(a, b):
        return a + b
    
    @staticmethod
    def multiply(a, b):
        return a * b

print(MathUtils.add(3, 4))
print(MathUtils.multiply(3, 4))

# 总结
# - 实例方法：访问实例属性，第一个参数是 self
# - 类方法：访问类属性，第一个参数是 cls，使用 @classmethod 装饰
# - 静态方法：不访问类或实例属性，使用 @staticmethod 装饰
