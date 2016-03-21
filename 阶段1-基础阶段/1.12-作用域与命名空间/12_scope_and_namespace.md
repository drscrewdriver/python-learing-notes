# 作用域与命名空间

## 学习目标

- 理解作用域的概念和类型
- 掌握 LEGB 规则
- 学会使用 global 和 nonlocal 关键字
- 理解命名空间的作用

## 作用域（Scope）

作用域是指变量可以被访问的范围。

### 局部作用域

```python
def test_function():
    local_var = "我是局部变量"
    print(local_var)

test_function()
# print(local_var)  # NameError: 在函数外部无法访问局部变量
```

### 全局作用域

```python
global_var = "我是全局变量"

def test_function():
    print(global_var)  # 可以访问全局变量

test_function()
print(global_var)  # 在函数外部也可以访问
```

### global 关键字

```python
count = 0

def increment():
    global count  # 声明使用全局变量
    count += 1
    print(f"Count is now {count}")

increment()  # Count is now 1
increment()  # Count is now 2
print(count)  # 2
```

### nonlocal 关键字

```python
def outer():
    count = 0
    
    def inner():
        nonlocal count  # 引用外层函数的变量
        count += 1
        print(f"Inner count: {count}")
    
    inner()
    print(f"Outer count: {count}")

outer()
# Inner count: 1
# Outer count: 1
```

### 作用域层级

```python
# 全局作用域
global_var = "全局变量"

def outer_function():
    # 闭包作用域
    closure_var = "闭包变量"
    
    def inner_function():
        # 局部作用域
        local_var = "局部变量"
        print(local_var)
    
    inner_function()

outer_function()
```

## 命名空间（Namespace）

命名空间是名称到对象的映射。

### 内置命名空间

```python
# 内置命名空间包含内置函数和类型
print(len("hello"))  # len 是内置函数
print(type(42))      # type 是内置函数
print(dir())         # 查看当前命名空间中的名称
```

### 全局命名空间

```python
# 在模块级别定义的变量和函数
global_var = "全局变量"

def global_function():
    pass

# 全局命名空间包含这些名称
print(dir())
```

### 局部命名空间

```python
def test_function():
    local_var = "局部变量"  # 局部命名空间
    print(local_var)

# 在函数调用时创建局部命名空间
test_function()
```

### 闭包命名空间

```python
def make_counter():
    count = 0
    
    def counter():
        nonlocal count
        count += 1
        return count
    
    return counter

c1 = make_counter()
c2 = make_counter()

print(c1())  # 1
print(c1())  # 2
print(c2())  # 1 - c2 有自己的 count
```

## LEGB 规则

Python 查找变量的顺序：Local → Enclosing → Global → Built-in

### L - Local（局部）

```python
def test():
    x = 10
    print(x)  # 10 - 局部作用域
```

### E - Enclosing（闭包）

```python
def outer():
    x = 20
    
    def inner():
        print(x)  # 20 - 从外层查找
    
    inner()

outer()
```

### G - Global（全局）

```python
x = 30

def test():
    print(x)  # 30 - 从全局查找

test()
```

### B - Built-in（内置）

```python
print(len)      # <built-in function len>
print(print)    # <built-in function print>
```

### 完整示例

```python
# 内置作用域
len = "自定义 len"

def outer():
    # 闭包作用域
    len = "闭包 len"
    
    def inner():
        # 局部作用域
        len = "局部 len"
        print(len)  # 局部 len
    
    inner()

outer()
# 输出：局部 len

# 在 outer 中访问闭包作用域
outer()
# 需要访问闭包作用域的 len
```

## 变量作用域陷阱

### 修改全局变量

```python
count = 0

def increment():
    # 不能直接修改全局变量
    count += 1  # TypeError

def increment_with_global():
    global count
    count += 1

increment_with_global()
print(count)  # 1
```

### 在循环中闭包陷阱

```python
# 错误示例
funcs = []
for i in range(3):
    funcs.append(lambda: i)

print([f() for f in funcs])  # [2, 2, 2] - 都捕获了同一个 i

# 正确示例
funcs = []
for i in range(3):
    funcs.append(lambda i=i: i)  # 默认参数捕获当前值

print([f() for f in funcs])  # [0, 1, 2]
```

### 使用类避免闭包问题

```python
class Counter:
    def __init__(self):
        self.count = 0
    
    def increment(self):
        self.count += 1
        return self.count

counter1 = Counter()
counter2 = Counter()

print(counter1.increment())  # 1
print(counter2.increment())  # 1
```

## 学习要点

- ✅ 局部变量在函数内部定义和访问
- ✅ 全局变量在模块级别定义
- ✅ global 用于修改全局变量
- ✅ nonlocal 用于修改外层函数变量
- ✅ LEGB 规则指导变量查找顺序
- ✅ 闭包可以访问外层作用域的变量

## 注意事项

- ⚠️ 避免在循环中修改全局变量
- ⚠️ 注意闭包中循环变量的陷阱
- ⚠️ 慎用 global 和 nonlocal
- ⚠️ 函数内部优先查找局部变量

## 下一步计划

接下来我们将学习模块导入与使用，包括：
- import 语句语法
- from...import 语法
- 导入模块和包
- 模块的__name__ 变量
- 相对导入和绝对导入
