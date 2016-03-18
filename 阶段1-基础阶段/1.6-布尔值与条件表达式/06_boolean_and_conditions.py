# 06_boolean_and_conditions.py - 布尔值与条件表达式示例

# 布尔值
true_val = True
false_val = False
empty_str = bool("")  # False
non_empty = bool("hello")  # True

# 比较运算符
x = 10
y = 20
print(x == y)  # False
print(x != y)  # True
print(x < y)   # True
print(x > y)   # False
print(x <= y)  # True
print(x >= y)  # False

# 逻辑运算符
print(True and True)   # True
print(True and False)  # False
print(False or True)   # True
print(not True)        # False

# 条件表达式
value = 10
result = "big" if value > 5 else "small"
print(result)  # "big"

# 三元表达式
is_adult = age >= 18
print("Adult" if is_adult else "Minor")

print("布尔值与条件表达式示例完成")
