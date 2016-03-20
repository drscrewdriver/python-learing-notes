# 函数定义与调用基础

## 学习目标

- 掌握函数的定义语法
- 学会调用函数并理解返回值
- 理解函数文档字符串的作用
- 掌握位置参数和关键字参数

## 函数基础

函数是组织好的、可重复使用的代码块，用于实现单一或相关联功能。

### 定义函数

```python
def greet():
    """简单的问候函数"""
    print("Hello, World!")

# 调用函数
greet()

# 输出：
# Hello, World!
```

### 带参数的函数

```python
def greet_person(name):
    """向指定的人问候"""
    print(f"Hello, {name}!")

greet_person("张三")
# 输出：Hello, 张三！

greet_person("李四")
# 输出：Hello, 李四！
```

### 带返回值的函数

```python
def add_numbers(a, b):
    """返回两个数的和"""
    return a + b

result = add_numbers(3, 5)
print(f"3 + 5 = {result}")  # 3 + 5 = 8

# 函数也可以返回 None
def print_message(msg):
    print(msg)
    return None

result = print_message("这是一条消息")
print(result)  # None
```

## 函数文档字符串

```python
def calculate_area(radius):
    """
    计算圆的面积
    
    参数:
        radius: 圆的半径
        
    返回:
        圆的面积
    """
    return 3.14159 * radius ** 2

# 查看函数文档字符串
help(calculate_area)
```

## 函数参数

### 位置参数

```python
def introduce(name, age, city):
    print(f"我叫{name}，今年{age}岁，来自{city}")

# 按顺序传递参数
introduce("张三", 25, "北京")  # 位置参数
# 输出：我叫张三，今年 25 岁，来自北京

# 位置参数必须按顺序
introduce(25, "北京", "张三")  # 错误！参数顺序混乱
```

### 关键字参数

```python
introduce(name="李四", age=30, city="上海")  # 关键字参数
# 输出：我叫李四，今年 30 岁，来自上海

introduce(age=28, city="广州", name="王五")  # 顺序可以不同
# 输出：我叫王五，今年 28 岁，来自广州

# 关键字参数可以混合使用
introduce("赵六", age=22, city="深圳")
# 输出：我叫赵六，今年 22 岁，来自深圳
```

### 默认参数

```python
def describe_person(name, age, city="北京"):
    """
    描述一个人
    
    参数:
        name: 姓名
        age: 年龄
        city: 城市，默认为北京
    """
    print(f"我叫{name}，今年{age}岁，来自{city}")

# 使用默认值
describe_person("张三", 25)
# 输出：我叫张三，今年 25 岁，来自北京

# 覆盖默认值
describe_person("李四", 30, "上海")
# 输出：我叫李四，今年 30 岁，来自上海

# 混合使用
describe_person("王五", age=28, city="广州")
# 输出：我叫王五，今年 28 岁，来自广州
```

## 学习要点

- ✅ 函数定义使用 def 关键字
- ✅ 函数可以接收参数并返回值
- ✅ 文档字符串解释函数的用途
- ✅ 位置参数按顺序传递
- ✅ 关键字参数可以指定参数名
- ✅ 默认参数有默认值

## 注意事项

- ⚠️ 位置参数必须按顺序传递
- ⚠️ 默认参数应放在位置参数之后
- ⚠️ 函数名是标识符，不是变量

## 下一步计划

接下来我们将学习函数参数与返回值，包括：
- 可变参数（*args 和**kwargs）
- 参数默认值陷阱
- 返回值的使用
- 函数返回值类型
