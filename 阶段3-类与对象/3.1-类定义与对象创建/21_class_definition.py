#!/usr/bin/env python3
"""
面向对象编程 - 类定义与对象创建示例
"""

class Person:
    """人类示例"""
    
    def __init__(self, name, age):
        """初始化人的属性"""
        self.name = name
        self.age = age
    
    def greet(self):
        """问候方法"""
        return f"Hello, my name is {self.name} and I am {self.age} years old."

class Calculator:
    """计算器类示例"""
    
    # 类属性
    brand = "PythonCalc"
    
    def __init__(self):
        """初始化计算器"""
        self.last_result = 0
    
    def add(self, a, b):
        """加法运算"""
        self.last_result = a + b
        return self.last_result
    
    def get_last_result(self):
        """获取上次计算结果"""
        return self.last_result

# 使用示例
def main():
    """主函数"""
    # 创建Person对象
    person1 = Person("Alice", 25)
    print(person1.greet())
    
    # 创建Calculator对象
    calc = Calculator()
    result = calc.add(10, 5)
    print(f"10 + 5 = {result}")
    print(f"Last result: {calc.get_last_result()}")
    print(f"Calculator brand: {Calculator.brand}")

if __name__ == "__main__":
    main()