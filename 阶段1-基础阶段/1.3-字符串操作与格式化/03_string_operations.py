# 03_string_operations.py - 字符串操作示例

# 字符串创建
text = "Hello, World!"
single = 'Python'
triple = """多行字符串
示例"""

# 索引和切片
text = "Python"
print(text[0])      # 'P'
print(text[-1])     # 'n'
print(text[0:3])    # 'Pyt'
print(text[::-1])   # 'nohtyP'

# 字符串方法
text = "  Hello World  "
print(text.strip())      # "Hello World"
print(text.lower())      # "hello world"
print(text.upper())      # "HELLO WORLD"
print(text.replace("World", "Python"))  # "  Hello Python  "
print(text.split())      # ['Hello', 'World']

# 字符串格式化
name = "Alice"
age = 25
text1 = f"Name: {name}, Age: {age}"
text2 = "Name: {}, Age: {}".format(name, age)
text3 = "Name: %s, Age: %d" % (name, age)

print("字符串操作示例完成")
