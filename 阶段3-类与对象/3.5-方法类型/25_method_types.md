# 方法类型详解：实例、类、静态方法

## 方法分类

Python中的方法主要分为三种类型，每种类型都有其特定的使用场景和语法特点：

1. **实例方法**：最常用的方法类型
2. **类方法**：操作类属性的方法
3. **静态方法**：不依赖类或实例状态的方法

## 实例方法

实例方法是类中最常用的方法类型，第一个参数必须是`self`，代表实例本身。

### 基本语法

```python
class MyClass:
    def instance_method(self, arg1, arg2):
        """实例方法"""
        return f"实例方法被调用，参数：{arg1}, {arg2}"
```

### 特点与用途

- **自动传递self**：调用时不需要显式传递self参数
- **访问实例属性**：可以访问和修改实例的属性
- **访问类属性**：可以访问类的属性，但不能修改
- **调用其他方法**：可以调用同一实例的其他方法

```python
class Student:
    def __init__(self, name, grade):
        self.name = name      # 实例属性
        self.grade = grade    # 实例属性
        self.courses = []     # 实例属性
    
    def add_course(self, course):
        """添加课程"""
        self.courses.append(course)
        return f"{self.name} 添加了课程：{course}"
    
    def get_average_score(self):
        """计算平均成绩"""
        if not self.courses:
            return 0
        return sum(course.score for course in self.courses) / len(self.courses)
```

## 类方法

类方法使用`@classmethod`装饰器定义，第一个参数是`cls`，代表类本身。

### 基本语法

```python
class MyClass:
    @classmethod
    def class_method(cls, arg1, arg2):
        """类方法"""
        return f"类方法被调用，参数：{arg1}, {arg2}"
```

### 特点与用途

- **自动传递cls**：调用时不需要显式传递cls参数
- **访问类属性**：可以访问和修改类的属性
- **创建替代构造函数**：常用于创建不同方式的对象
- **工厂方法**：用于创建类的不同变体

```python
class Date:
    def __init__(self, year, month, day):
        self.year = year
        self.month = month
        self.day = day
    
    @classmethod
    def from_string(cls, date_string):
        """从字符串创建日期对象"""
        year, month, day = map(int, date_string.split('-'))
        return cls(year, month, day)
    
    @classmethod
    def today(cls):
        """创建今天的日期对象"""
        import datetime
        today = datetime.date.today()
        return cls(today.year, today.month, today.day)
```

## 静态方法

静态方法使用`@staticmethod`装饰器定义，不需要特殊的第一个参数。

### 基本语法

```python
class MyClass:
    @staticmethod
    def static_method(arg1, arg2):
        """静态方法"""
        return f"静态方法被调用，参数：{arg1}, {arg2}"
```

### 特点与用途

- **无特殊参数**：不需要self或cls参数
- **独立功能**：通常实现与类相关但不依赖类状态的功能
- **工具函数**：作为组织相关工具函数的方式
- **性能优势**：比实例方法稍微高效（不需要绑定）

```python
class MathUtils:
    @staticmethod
    def add(a, b):
        """加法运算"""
        return a + b
    
    @staticmethod
    def multiply(a, b):
        """乘法运算"""
        return a * b
    
    @staticmethod
    def is_even(number):
        """判断是否为偶数"""
        return number % 2 == 0
```

## 方法选择指南

### 使用实例方法的情况

- 需要访问或修改实例属性
- 需要调用其他实例方法
- 方法的行为依赖于实例的状态

### 使用类方法的情况

- 需要访问或修改类属性
- 需要创建替代构造函数
- 实现工厂模式
- 方法的行为依赖于类的状态

### 使用静态方法的情况

- 方法不依赖于实例或类的状态
- 方法是独立的工具函数
- 需要组织相关的工具函数
- 追求稍微更好的性能

## 学习要点

- 理解三种方法类型的语法差异
- 掌握每种方法的使用场景
- 学会选择合适的方法类型
- 了解方法调用的内部机制

## 注意事项

- 实例方法不能在没有实例的情况下调用
- 类方法可以访问但不能修改实例属性
- 静态方法完全独立于类和实例的状态
- 选择方法类型时要考虑代码的可读性和维护性