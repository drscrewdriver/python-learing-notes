# 属性与方法基础

## 实例属性与类属性

在Python中，属性可以分为实例属性和类属性两种：

- **实例属性**：属于特定对象，每个对象都有自己的副本
- **类属性**：属于类本身，所有对象共享同一个类属性

### 实例属性

实例属性通常在`__init__`方法中定义，使用`self`前缀：

```python
class Car:
    def __init__(self, brand, model, year):
        self.brand = brand  # 实例属性
        self.model = model    # 实例属性
        self.year = year      # 实例属性
        self.odometer = 0     # 实例属性，默认值
```

### 类属性

类属性在类体中直接定义，不需要`self`：

```python
class Car:
    wheels = 4  # 类属性，所有汽车都有4个轮子
    
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model
```

## 方法的类型

Python中的方法主要分为三种类型：

### 实例方法

最常用的方法类型，第一个参数必须是`self`：

```python
class Student:
    def __init__(self, name, grade):
        self.name = name
        self.grade = grade
    
    def study(self, subject):
        return f"{self.name} is studying {subject}"
```

### 类方法

使用`@classmethod`装饰器，第一个参数是`cls`：

```python
class Student:
    school_name = "Python High School"
    
    @classmethod
    def get_school_name(cls):
        return cls.school_name
```

### 静态方法

使用`@staticmethod`装饰器，不需要特殊参数：

```python
class MathUtils:
    @staticmethod
    def add(a, b):
        return a + b
```

## 属性访问控制

Python使用命名约定来表示属性的访问级别：

- **公有属性**：普通命名，如`name`
- **受保护属性**：单下划线前缀，如`_name`
- **私有属性**：双下划线前缀，如`__name`

## 学习要点

- 理解实例属性和类属性的区别
- 掌握三种方法类型的使用场景
- 了解Python的属性访问控制约定
- 学会正确使用`self`、`cls`参数

## 注意事项

- 实例属性在每个对象中独立存在
- 类属性在所有对象间共享
- 方法命名要有意义，体现其功能
- 遵循Python的命名约定和最佳实践