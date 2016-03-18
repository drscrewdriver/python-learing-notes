# 04_lists_and_tuples.py - 列表与元组示例

# 列表操作
numbers = [1, 2, 3, 4, 5]
mixed = [1, "hello", 3.14, True]
empty = []
list_from_range = list(range(5))

# 索引和切片
numbers = [0, 1, 2, 3, 4, 5]
print(numbers[0])    # 0
print(numbers[2:5])  # [2, 3, 4]
print(numbers[-1])   # 5

# 常用方法
numbers.append(6)
numbers.insert(0, -1)
numbers.remove(3)
numbers.pop()
numbers.clear()

# 列表推导式
squares = [x**2 for x in range(10)]
evens = [x for x in range(20) if x % 2 == 0]

# 元组
empty_tuple = ()
single = (42,)
two_items = (1, 2)
mixed_tuple = (1, "hello", 3.14)

# 元组解包
a, b = (1, 2)
point = (1, 2, 3)
x, y, z = point

print("列表与元组示例完成")
