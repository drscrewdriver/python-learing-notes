# 07_if_statements.py - if 条件语句示例

# 基本 if 语句
x = 10
if x > 5:
    print("x is greater than 5")

# if-else 语句
score = 85
if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
elif score >= 70:
    grade = "C"
else:
    grade = "D"
print(f"Grade: {grade}")

# if-elif-else 语句
age = 20
if age < 13:
    category = "Child"
elif age < 20:
    category = "Teenager"
elif age < 60:
    category = "Adult"
else:
    category = "Senior"
print(f"Category: {category}")

print("if 条件语句示例完成")
