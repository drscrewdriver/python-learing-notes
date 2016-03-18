# 布尔值与条件表达式

## 学习目标

- 理解布尔值的概念和转换规则
- 掌握比较运算符和逻辑运算符
- 学会使用条件表达式（三元运算符）
- 了解运算符优先级

## 布尔值（Boolean）

布尔值是 Python 中的逻辑数据类型，只有两个值：True 和 False。

### 布尔值基础

```python
# 布尔值定义
is_student = True
is_working = False

# 布尔运算
print(True and False)   # False
print(True or False)    # True
print(not True)         # False
```

### 布尔转换

```python
# 以下值会被转换为 False
print(bool(0))      # False
print(bool(""))     # False
print(bool([]))     # False
print(bool(None))   # False

# 其他值都会被转换为 True
print(bool(1))      # True
print(bool("hello")) # True
print(bool([1, 2])) # True
```

## 比较运算符

```python
x = 10
y = 20

print(x == y)   # False - 等于
print(x != y)   # True - 不等于
print(x < y)    # True - 小于
print(x > y)    # False - 大于
print(x <= y)   # True - 小于等于
print(x >= y)   # False - 大于等于
```

## 逻辑运算符

```python
# and - 与运算
print(True and True)    # True
print(True and False)   # False
print(False and False)  # False

# or - 或运算
print(True or True)     # True
print(True or False)    # True
print(False or False)   # False

# not - 非运算
print(not True)         # False
print(not False)        # True
```

### 逻辑运算符短路特性

```python
# and 短路：左边为 False 时，不执行右边
result = False and 1/0  # 不会抛出 ZeroDivisionError

# or 短路：左边为 True 时，不执行右边
result = True or 1/0    # 不会抛出 ZeroDivisionError
```

## 条件表达式（三元运算符）

```python
# 基本语法：value_if_true if condition else value_if_false

age = 18
status = "成年人" if age >= 18 else "未成年人"
print(status)  # 成年人

# 复杂条件表达式
score = 85
grade = "优秀" if score >= 90 else "良好" if score >= 80 else "及格" if score >= 60 else "不及格"
print(grade)  # 良好

# 嵌套三元表达式（不推荐）
result = True if x > 0 else (False if x < 0 else 0)
```

## 成员运算符

```python
# in - 在序列中
fruits = ["apple", "banana", "orange"]
print("apple" in fruits)      # True
print("grape" in fruits)      # False

# not in - 不在序列中
print("apple" not in fruits)  # False
print("grape" not in fruits)  # True

# 在字典中查找键
person = {"name": "张三", "age": 25}
print("name" in person)       # True
print("job" in person)        # False
```

## 身份运算符

```python
# is - 是同一个对象
x = [1, 2, 3]
y = x
z = [1, 2, 3]

print(x is y)   # True - x 和 y 指向同一个对象
print(x is z)   # False - x 和 z 是不同的对象，尽管内容相同

# is not - 不是同一个对象
print(x is not y)  # False
print(x is not z)  # True

# None 的特殊性
print(None is None)  # True
print(None == None)  # True
```

## 运算符优先级

```python
# 优先级从高到低：
# 1. 括号 ()
# 2. 算术运算符：**, *, /, //, %, +, -
# 3. 比较运算符：==, !=, <, >, <=, >=
# 4. 逻辑运算符：not, and, or

result = 2 + 3 * 5 > 10 and not False
# 等价于：((2 + (3 * 5)) > 10) and (not False)
# 即：(17 > 10) and True
# 即：True and True
# 结果：True
print(result)

# 使用括号明确优先级
result = (2 + 3 * 5) > 10 and not False
print(result)  # True
```

## 真值测试

```python
# 空序列和 None 为 False
print(bool([]))       # False
print(bool(()))       # False
print(bool({}))       # False
print(bool(None))     # False

# 非空序列为 True
print(bool([1]))      # True
print(bool(("a")))    # True
print(bool({"a": 1})) # True

# 自定义类的__bool__和__len__
class Empty:
    def __bool__(self):
        return False

class NonEmpty:
    def __bool__(self):
        return True

print(bool(Empty()))  # False
print(bool(NonEmpty()))  # True
```

## 学习要点

- ✅ 使用布尔值进行条件判断
- ✅ 条件表达式简洁替代 if-else
- ✅ 注意运算符优先级
- ✅ 理解短路求值特性

## 注意事项

- ⚠️ 避免使用 `==` 比较列表、字典等可变对象（使用 `is` 比较对象身份）
- ⚠️ 注意空序列、None 的真值测试
- ⚠️ 复杂条件表达式可读性较差，建议使用 if-elif-else

## 下一步计划

接下来我们将学习 if 条件语句详解，包括：
- if 语句基本语法
- elif 和 else 分支
- if 语句嵌套
- if 语句中的 pass 语句
