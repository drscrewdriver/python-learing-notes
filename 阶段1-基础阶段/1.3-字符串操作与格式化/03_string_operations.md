# 字符串操作与格式化

## 字符串基础

Python 中的字符串是不可变的序列：

```python
# 创建字符串
text = "Hello, World!"
single = 'Python'
triple = """多行字符串
示例"""
```

## 字符串索引和切片

```python
text = "Python"

# 索引
print(text[0])   # 'P'
print(text[-1])  # 'n'

# 切片
print(text[0:3])    # 'Pyt'
print(text[:3])     # 'Pyt'
print(text[3:])     # 'hon'
print(text[::-1])   # 'nohtyP' (反转)
```

## 字符串方法

```python
text = "  Hello World  "

# 去除空白
text.strip()      # "Hello World"
text.lower()      # "hello world"
text.upper()      # "HELLO WORLD"
text.replace("World", "Python")  # "  Hello Python  "
text.split()      # ['Hello', 'World']
text.join(["a", "b"])  # "ab"
```

## 字符串格式化

```python
name = "Alice"
age = 25

# f-string (Python 3.6+)
text = f"Name: {name}, Age: {age}"

# .format()
text = "Name: {}, Age: {}".format(name, age)

# % 格式化
text = "Name: %s, Age: %d" % (name, age)
```

## 总结

字符串是 Python 中最常用的数据类型之一，拥有丰富的操作方法。
