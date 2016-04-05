# 类属性与实例属性详解

## 属性的分类

在Python中，属性可以分为三种主要类型：

1. **实例属性**：属于特定对象，每个对象独立拥有
2. **类属性**：属于类本身，所有对象共享
3. **私有属性**：通过名称改写实现访问控制

## 实例属性详解

实例属性在每个对象中独立存在，修改一个对象的实例属性不会影响其他对象。

### 实例属性的定义

实例属性通常在`__init__`方法中定义：

```python
class Student:
    def __init__(self, name, age):
        self.name = name  # 实例属性
        self.age = age    # 实例属性
        self.grades = []  # 实例属性，默认值为空列表
```

### 动态添加实例属性

Python允许在运行时动态添加实例属性：

```python
student = Student("张三", 20)
student.email = "zhangsan@example.com"  # 动态添加属性
student.grades.append(95)  # 修改现有属性
```

## 类属性详解

类属性定义在类体中，所有实例共享同一个类属性。

### 类属性的定义

```python
class Student:
    school_name = "Python高中"  # 类属性
    total_students = 0         # 类属性
    
    def __init__(self, name):
        self.name = name
        Student.total_students += 1  # 修改类属性
```

### 类属性的访问

可以通过类名或实例名访问类属性：

```python
# 通过类名访问（推荐）
print(Student.school_name)
print(Student.total_students)

# 通过实例访问
student = Student("李四")
print(student.school_name)  # 也能访问类属性
```

## 属性查找顺序

当访问属性时，Python按照以下顺序查找：

1. 实例属性
2. 类属性
3. 父类的类属性

### 属性遮蔽

如果实例属性和类属性同名，实例属性会遮蔽类属性：

```python
class MyClass:
    value = "类属性"
    
    def __init__(self):
        self.value = "实例属性"  # 遮蔽类属性

obj = MyClass()
print(obj.value)  # 输出：实例属性
print(MyClass.value)  # 输出：类属性
```

## 私有属性

Python通过名称改写（name mangling）实现私有属性：

```python
class BankAccount:
    def __init__(self, account_number, balance):
        self.account_number = account_number  # 公有属性
        self.__balance = balance               # 私有属性
    
    def get_balance(self):
        return self.__balance  # 内部访问私有属性
    
    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
```

## 属性访问的最佳实践

### 1. 使用属性访问器

```python
class Temperature:
    def __init__(self, celsius=0):
        self._celsius = celsius  # 受保护属性
    
    @property
    def celsius(self):
        return self._celsius
    
    @celsius.setter
    def celsius(self, value):
        if value < -273.15:
            raise ValueError("温度不能低于绝对零度")
        self._celsius = value
```

### 2. 合理使用类属性

类属性适合存储所有实例共享的数据：

```python
class GameSettings:
    screen_width = 800   # 类属性
    screen_height = 600  # 类属性
    fps = 60            # 类属性
```

## 学习要点

- 理解实例属性和类属性的区别
- 掌握属性查找顺序和遮蔽机制
- 了解私有属性的实现方式
- 学会合理使用属性访问器
- 遵循属性命名的最佳实践

## 注意事项

- 避免实例属性和类属性同名
- 类属性适合存储共享数据
- 使用受保护属性（单下划线）表示内部使用
- 使用属性装饰器提供更好的访问控制