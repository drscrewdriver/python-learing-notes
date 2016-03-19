# if 条件语句详解

## 学习目标

- 掌握 if 语句的基本语法
- 学会使用 if-elif-else 多分支结构
- 理解条件语句的嵌套
- 掌握复合条件的写法

## if 语句基础

if 语句用于根据条件执行不同的代码块。

### 基本 if 语句

```python
age = 18
if age >= 18:
    print("你是成年人")
```

### if-else 语句

```python
age = 16
if age >= 18:
    print("你是成年人")
else:
    print("你是未成年人")
```

### if-elif-else 语句

```python
score = 85
if score >= 90:
    print("优秀")
elif score >= 80:
    print("良好")
elif score >= 70:
    print("中等")
elif score >= 60:
    print("及格")
else:
    print("不及格")
```

## 条件语句的嵌套

```python
age = 25
has_license = True

if age >= 18:
    if has_license:
        print("可以开车")
    else:
        print("需要先考取驾照")
else:
    print("年龄太小，不能开车")

# 简化嵌套（推荐）
if age >= 18 and has_license:
    print("可以开车")
else:
    print("不能开车")
```

## 复合条件

```python
# 使用 and
age = 25
income = 50000
if age >= 21 and income >= 30000:
    print("可以申请信用卡")

# 使用 or
is_student = True
is_senior = False
if is_student or is_senior:
    print("可以享受折扣")

# 使用 not
is_raining = False
if not is_raining:
    print("可以出去散步")

# 混合使用
if (age >= 18 and has_license) or is_student:
    print("可以进入公园")
```

## 条件表达式与 if 语句

```python
# 使用条件表达式（简洁）
age = 20
status = "成年人" if age >= 18 else "未成年人"

# 使用 if 语句（更清晰，适合复杂逻辑）
if age >= 18:
    status = "成年人"
else:
    status = "未成年人"

# 复杂逻辑使用 if-elif-else
if age < 13:
    category = "儿童"
elif age < 18:
    category = "青少年"
elif age < 60:
    category = "成年人"
else:
    category = "老年人"
```

## if 语句中的 pass

```python
# 当 if 条件没有执行代码时使用 pass
year = 2024
if year % 4 == 0:
    pass  # 闰年判断逻辑
else:
    pass  # 平年判断逻辑
```

## 三元表达式与 if 语句的对比

```python
# 简单条件使用三元表达式
age = 18
status = "成年人" if age >= 18 else "未成年人"

# 复杂条件使用 if-else
if age >= 18:
    status = "成年人"
else:
    status = "未成年人"

# 多条件判断必须使用 if-elif-else
score = 75
grade = "优秀" if score >= 90 else "良好" if score >= 80 else "及格" if score >= 60 else "不及格"

# 更清晰的写法
if score >= 90:
    grade = "优秀"
elif score >= 80:
    grade = "良好"
elif score >= 60:
    grade = "及格"
else:
    grade = "不及格"
```

## 学习要点

- ✅ if 语句是条件判断的基础
- ✅ elif 用于多分支判断，避免过长的 if-else 嵌套
- ✅ 复杂逻辑使用 if-elif-else 比三元表达式更清晰
- ✅ 使用 pass 占位，避免空 if 语句报错

## 注意事项

- ⚠️ if 语句块必须用缩进表示代码属于该分支
- ⚠️ 避免过深的嵌套，使用早期返回或函数提取
- ⚠️ 条件表达式适合简单判断，复杂逻辑使用 if-else

## 下一步计划

接下来我们将学习 for 循环与迭代器，包括：
- for 循环基本语法
- range() 函数使用
- enumerate() 和 zip() 函数
- 循环控制语句（break、continue、pass）
