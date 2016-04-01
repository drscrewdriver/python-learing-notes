# 类定义与对象创建

## 什么是面向对象编程

面向对象编程（OOP）是一种程序设计范式，它将数据和行为封装在对象中。与面向过程编程不同，OOP让代码更加模块化、可重用和易于维护。

Python中的面向对象编程基于几个核心概念：类（Class）、对象（Object）、封装（Encapsulation）、继承（Inheritance）和多态（Polymorphism）。

## 类的基本概念

类是创建对象的蓝图或模板。它定义了对象的属性和方法。在Python中，使用`class`关键字来定义类。

### 最简单的类定义

```python
class Person:
    pass

# 创建对象
p = Person()
print(type(p))  # <class '__main__.Person'>
```

### 包含属性和方法的类

```python
class Dog:
    # 类属性
    species = "Canis familiaris"
    
    def __init__(self, name, age):
        # 实例属性
        self.name = name
        self.age = age
    
    def bark(self):
        return f"{self.name} says Woof!"

# 创建对象
dog1 = Dog("Buddy", 3)
print(dog1.bark())  # Buddy says Woof!
```

## 对象创建过程详解

当创建一个对象时，Python会执行以下步骤：

1. **内存分配**：为对象分配内存空间
2. **初始化**：调用`__init__`方法初始化对象
3. **返回对象引用**：返回对新创建对象的引用

## 学习要点

- 类是对象的模板，对象是类的实例
- `self`参数代表对象本身，是实例方法的第一个参数
- `__init__`方法是构造函数，在创建对象时自动调用
- 类属性属于类本身，实例属性属于具体的对象

## 注意事项

- 类名应该使用驼峰命名法（如`MyClass`）
- 方法名应该使用小写字母加下划线（如`my_method`）
- 始终记得在实例方法中包含`self`参数
- 类定义后需要创建对象才能使用