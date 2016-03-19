# for 循环与迭代器

## 学习目标

- 掌握 for 循环的基本语法
- 学会使用 range() 函数
- 理解 enumerate() 和 zip() 函数
- 掌握循环控制语句（break、continue、pass）

## for 循环基础

for 循环用于遍历序列中的元素。

### 基本 for 循环

```python
# 遍历列表
fruits = ["apple", "banana", "orange"]
for fruit in fruits:
    print(fruit)

# 遍历字符串
for char in "Python":
    print(char)

# 遍历元组
coordinates = (10, 20, 30)
for coord in coordinates:
    print(coord)

# 遍历集合
colors = {"red", "green", "blue"}
for color in colors:
    print(color)
```

### range() 函数

```python
# range(stop) - 从 0 到 stop-1
for i in range(5):
    print(i)  # 0, 1, 2, 3, 4

# range(start, stop) - 从 start 到 stop-1
for i in range(2, 5):
    print(i)  # 2, 3, 4

# range(start, stop, step) - 从 start 到 stop-1，步长为 step
for i in range(0, 10, 2):
    print(i)  # 0, 2, 4, 6, 8

# 负数步长（倒序）
for i in range(10, 0, -1):
    print(i)  # 10, 9, 8, 7, 6, 5, 4, 3, 2, 1
```

### enumerate() 函数

```python
# 获取索引和值
fruits = ["apple", "banana", "orange"]
for index, fruit in enumerate(fruits):
    print(f"{index}: {fruit}")

# 指定起始索引
for index, fruit in enumerate(fruits, start=1):
    print(f"{index}: {fruit}")

# 获取列表长度
length = len(fruits)
for index, fruit in enumerate(fruits):
    print(f"第{index + 1}个水果：{fruit}")
```

### zip() 函数

```python
# 合并两个列表
names = ["Alice", "Bob", "Charlie"]
ages = [25, 30, 35]
for name, age in zip(names, ages):
    print(f"{name}: {age}岁")

# 合并多个列表
colors = ["red", "green", "blue"]
values = [1, 2, 3]
for color, value in zip(colors, values):
    print(f"{color}: {value}")

# 处理不同长度的列表
names = ["Alice", "Bob"]
ages = [25, 30, 35, 40]
for name, age in zip(names, ages):
    print(f"{name}: {age}岁")
# 最后一个年龄不会被处理
```

## 遍历字典

```python
person = {"name": "张三", "age": 25, "city": "北京"}

# 遍历键
for key in person:
    print(key)

# 遍历值
for value in person.values():
    print(value)

# 遍历键值对
for key, value in person.items():
    print(f"{key}: {value}")

# 使用 enumerate 遍历字典
for index, (key, value) in enumerate(person.items()):
    print(f"{index + 1}. {key}: {value}")
```

## 循环控制语句

### break 语句

```python
# 找到第一个大于 10 的数字
numbers = [3, 7, 15, 8, 12, 6]
for num in numbers:
    if num > 10:
        print(f"找到第一个大于 10 的数字：{num}")
        break

# 遍历字符串查找子串
text = "Hello World"
for char in text:
    if char == "W":
        print(f"找到字符：{char}")
        break
else:
    print("未找到字符")
```

### continue 语句

```python
# 打印所有偶数
for i in range(10):
    if i % 2 != 0:
        continue
    print(i)  # 0, 2, 4, 6, 8

# 跳过特定元素
fruits = ["apple", "banana", "orange", "grape"]
for fruit in fruits:
    if fruit == "banana":
        continue
    print(fruit)  # apple, orange, grape
```

### pass 语句

```python
# 空循环体
for i in range(5):
    pass  # 占位，避免语法错误

# 条件判断为空时使用 pass
year = 2024
if year % 4 == 0:
    pass  # 闰年逻辑待添加
else:
    pass  # 平年逻辑待添加
```

## 列表推导式中的 for 循环

```python
# 创建平方数列表
squares = [x**2 for x in range(10)]

# 带条件的列表推导式
even_squares = [x**2 for x in range(10) if x % 2 == 0]

# 嵌套循环
matrix = [[i + j for j in range(3)] for i in range(3)]
print(matrix)  # [[0, 1, 2], [1, 2, 3], [2, 3, 4]]

# 使用 enumerate 的列表推导式
letters = [chr(i) for i in range(ord('a'), ord('z') + 1)]
```

## 迭代器基础

### 什么是迭代器

```python
# 迭代器是实现了__iter__和__next__方法的对象
# 可以使用 iter() 和 next() 函数

my_list = [1, 2, 3]
my_iter = iter(my_list)

print(next(my_iter))  # 1
print(next(my_iter))  # 2
print(next(my_iter))  # 3
# next(my_iter)  # TypeError: StopIteration
```

### 常见的可迭代对象

```python
# 列表、元组、集合、字典、字符串都是可迭代对象
print(list("hello"))      # ['h', 'e', 'l', 'l', 'o']
print(list({"a": 1, "b": 2}))  # ['a', 'b']
print(list((1, 2, 3)))    # [1, 2, 3]
```

## 学习要点

- ✅ for 循环是遍历序列的主要方式
- ✅ range() 函数用于生成数字序列
- ✅ enumerate() 同时获取索引和值
- ✅ zip() 合并多个可迭代对象
- ✅ break 和 continue 控制循环流程
- ✅ for-else 在循环正常结束时执行

## 注意事项

- ⚠️ 避免在循环中修改列表长度
- ⚠️ 使用 enumerate() 代替手动管理索引
- ⚠️ for-else 容易被误解，else 在循环正常结束时执行
- ⚠️ 注意 break 会跳过 else 块

## 下一步计划

接下来我们将学习 while 循环与循环控制，包括：
- while 循环基本语法
- while 循环与 for 循环的区别
- 循环中的嵌套循环
- 循环性能优化技巧
