# 函数参数与返回值

## 学习目标

- 掌握各种参数类型（必需参数、默认参数、可变参数）
- 学会使用*args 和**kwargs
- 理解函数的返回值类型
- 掌握返回多个值和复杂对象

## 参数类型

### 必需参数

```python
def greet(name, age):
    """向某人问候"""
    print(f"Hello {name}, you are {age} years old.")

greet("张三", 25)  # 必须提供两个参数
# greet("张三")  # TypeError: 缺少必需参数
```

### 默认参数

```python
def greet(name, age=18):
    """向某人问候，年龄有默认值"""
    print(f"Hello {name}, you are {age} years old.")

greet("张三")       # 使用默认年龄 18
greet("李四", 25)   # 覆盖默认值

# 注意：默认参数使用可变对象会有陷阱
def append_to_list(item, my_list=[]):
    my_list.append(item)
    return my_list

print(append_to_list(1))  # [1]
print(append_to_list(2))  # [1, 2] - 陷阱！默认参数被修改了
```

### 位置参数和关键字参数

```python
def introduce(name, age, city, job):
    print(f"{name} ({age}岁) 来自{city}，职业是{job}")

# 位置参数
introduce("张三", 25, "北京", "工程师")

# 关键字参数
introduce(name="李四", age=30, city="上海", job="设计师")

# 混合使用
introduce("王五", 28, city="广州", job="教师")

# 位置参数必须在关键字参数之前
introduce(25, name="赵六", city="深圳")  # TypeError
```

### 可变参数*args

```python
# *args - 接收任意数量的位置参数
def add_numbers(*args):
    total = 0
    for num in args:
        total += num
    return total

print(add_numbers(1, 2, 3))        # 6
print(add_numbers(1, 2, 3, 4, 5))  # 15
print(add_numbers())               # 0 - 没有参数

# 实际应用：计算平均值
def average(*numbers):
    if not numbers:
        return 0
    return sum(numbers) / len(numbers)

print(average(10, 20, 30))  # 20.0
```

### 可变参数**kwargs

```python
# **kwargs - 接收任意数量的关键字参数
def print_info(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}")

print_info(name="张三", age=25, city="北京")
# 输出：
# name: 张三
# age: 25
# city: 北京

# 混合使用*args 和**kwargs
def flexible_function(*args, **kwargs):
    print(f"位置参数：{args}")
    print(f"关键字参数：{kwargs}")

flexible_function(1, 2, 3, name="张三", age=25)
# 位置参数：(1, 2, 3)
# 关键字参数：{'name': '张三', 'age': 25}
```

### 参数顺序规则

```python
def function(a, b, c=10, *args, d=20, **kwargs):
    """参数顺序规则：
    1. 必需位置参数
    2. 默认位置参数
    3. *args
    4. 必需关键字参数
    5. **kwargs
    """
    print(f"a={a}, b={b}, c={c}, args={args}, d={d}, kwargs={kwargs}")

# 正确调用
function(1, 2)
function(1, 2, 3)
function(1, 2, c=4)
function(1, 2, 3, 4, 5)
function(1, 2, 3, 4, 5, d=6)
function(1, 2, 3, d=4, e=5)

# 错误调用
function(c=1, a=2)  # TypeError: 位置参数必须在关键字参数之前
```

## 返回值

### 返回单个值

```python
def square(x):
    """返回 x 的平方"""
    return x ** 2

result = square(5)
print(result)  # 25

# 函数也可以没有 return，返回 None
def print_message(msg):
    print(msg)

result = print_message("Hello")
print(result)  # None
```

### 返回多个值

```python
def get_stats(numbers):
    """返回统计信息"""
    total = sum(numbers)
    average = total / len(numbers)
    maximum = max(numbers)
    minimum = min(numbers)
    return total, average, maximum, minimum

numbers = [1, 2, 3, 4, 5]
total, avg, max_val, min_val = get_stats(numbers)
print(f"Total: {total}, Average: {avg}, Max: {max_val}, Min: {min_val}")
# Total: 15, Average: 3.0, Max: 5, Min: 1
```

### 返回字典

```python
def create_person(name, age, city):
    """返回人员信息字典"""
    return {
        "name": name,
        "age": age,
        "city": city
    }

person = create_person("张三", 25, "北京")
print(person)  # {'name': '张三', 'age': 25, 'city': '北京'}
```

### 返回列表

```python
def get_even_numbers(limit):
    """返回指定范围内的偶数列表"""
    return [i for i in range(limit + 1) if i % 2 == 0]

evens = get_even_numbers(10)
print(evens)  # [0, 2, 4, 6, 8, 10]
```

### 返回元组

```python
def get_coordinates(x, y):
    """返回坐标元组"""
    return (x, y)

point = get_coordinates(3, 4)
print(point)  # (3, 4)
print(point[0])  # 3
```

### 返回生成器

```python
def count_up_to(n):
    """返回一个生成器，从 1 计数到 n"""
    for i in range(1, n + 1):
        yield i

counter = count_up_to(5)
print(list(counter))  # [1, 2, 3, 4, 5]
```

## 学习要点

- ✅ 必需参数必须按顺序提供
- ✅ 默认参数放在必需参数之后
- ✅ *args 接收任意位置参数
- ✅ **kwargs 接收任意关键字参数
- ✅ 函数可以返回多种类型
- ✅ 返回多个值使用元组

## 注意事项

- ⚠️ 默认参数使用可变对象会导致陷阱
- ⚠️ 参数顺序：必需位置参数 → 默认位置参数 → *args → 必需关键字参数 → **kwargs
- ⚠️ 函数返回值的类型可以是任何 Python 对象

## 下一步计划

接下来我们将学习作用域与命名空间，包括：
- 局部变量和全局变量
- LEGB 作用域规则
- nonlocal 和 global 关键字
- 命名空间与作用域的关系
