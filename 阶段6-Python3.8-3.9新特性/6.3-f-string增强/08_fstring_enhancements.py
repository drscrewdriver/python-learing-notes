# 08_fstring_enhancements.py - f-string 增强示例

# 属性访问
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

person = Person("Alice", 25)

# f-string 增强
print(f"{person.name}")           # Alice
print(f"{person.age}")            # 25
print(f"{person.name.upper()}")   # ALICE

# 方法调用
print(f"{person.get_greeting()}")  # Hello, Alice!

# 链式调用
print(f"{person.name.upper()!r}")  # 'ALICE'

# 日志记录
from datetime import datetime
logger = Logger()
print(f"{datetime.now()} - {logger.get_level()}")

# 数据格式化
user = User(name="Alice", email="alice@example.com")
print(f"{user.name} <{user.email}>")

print("f-string 增强示例完成")
