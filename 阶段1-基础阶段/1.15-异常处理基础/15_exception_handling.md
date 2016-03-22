# 异常处理基础

## 学习目标

- 理解异常的概念和产生原因
- 掌握 try-except 语句的使用
- 学会处理多个异常
- 理解 else 和 finally 的作用
- 掌握自定义异常类
- 了解异常处理最佳实践

## 什么是异常

异常是程序执行过程中出现的错误，如果不处理会导致程序崩溃。

### 常见异常类型

```python
# ZeroDivisionError - 除零错误
result = 10 / 0  # ZeroDivisionError: division by zero

# ValueError - 值错误
number = int("abc")  # ValueError: invalid literal for int()

# TypeError - 类型错误
result = "10" + 5  # TypeError: unsupported operand type

# FileNotFoundError - 文件未找到
with open("nonexistent.txt", "r") as f:
    content = f.read()  # FileNotFoundError

# KeyError - 键错误
data = {"name": "张三"}
age = data["age"]  # KeyError: 'age'

# IndexError - 索引错误
numbers = [1, 2, 3]
print(numbers[5])  # IndexError: list index out of range

# AttributeError - 属性错误
text = "hello"
text.append("world")  # AttributeError: 'str' object has no attribute 'append'
```

## try-except 基础

```python
try:
    result = 10 / 0
    print(result)
except ZeroDivisionError:
    print("错误：不能除以零")

# 输出：
# 错误：不能除以零
```

### 捕获特定异常

```python
try:
    number = int(input("请输入一个数字："))
    result = 10 / number
    print(f"结果是：{result}")
except ValueError:
    print("错误：请输入有效的数字")
except ZeroDivisionError:
    print("错误：不能除以零")
except FileNotFoundError:
    print("错误：文件不存在")
except Exception as e:
    print(f"未知错误：{type(e).__name__}: {e}")
```

### else 子句

```python
try:
    number = int(input("请输入一个数字："))
    result = 10 / number
except ValueError:
    print("错误：请输入有效的数字")
except ZeroDivisionError:
    print("错误：不能除以零")
else:
    # 如果没有异常，执行 else 中的代码
    print(f"结果是：{result}")
```

### finally 子句

```python
file_handle = None
try:
    file_handle = open("data.txt", "r", encoding="utf-8")
    content = file_handle.read()
    print(content)
except FileNotFoundError:
    print("错误：文件不存在")
except IOError as e:
    print(f"IO 错误：{e}")
finally:
    # 无论是否发生异常，都会执行
    if file_handle:
        file_handle.close()
    print("文件已关闭")
```

## 处理多个异常

### 使用多个 except

```python
try:
    number = int(input("请输入一个数字："))
    result = 10 / number
    print(f"结果是：{result}")
except ValueError:
    print("错误：请输入有效的数字")
except ZeroDivisionError:
    print("错误：不能除以零")
except FileNotFoundError:
    print("错误：文件不存在")
except KeyError:
    print("错误：键不存在")
except IndexError:
    print("错误：索引越界")
except Exception as e:
    # 捕获所有其他异常
    print(f"未知错误：{type(e).__name__}: {e}")
```

### 异常层次结构

```python
# Python 异常层次结构
# BaseException
# ├── SystemExit
# ├── KeyboardInterrupt
# └── Exception
#     ├── ArithmeticError
#     │   ├── FloatingPointError
#     │   ├── OverflowError
#     │   └── ZeroDivisionError
#     ├── AttributeError
#     ├── BufferError
#     ├── EOFError
#     ├── ImportError
#     │   └── ModuleNotFoundError
#     ├── IndexError
#     ├── KeyError
#     ├── MemoryError
#     ├── NameError
#     │   └── UnboundLocalError
#     ├── OSError
#     │   ├── FileNotFoundError
#     │   └── IsADirectoryError
#     ├── RuntimeError
#     ├── SyntaxError
#     │   ├── IndentationError
#     │   └── SyntaxWarning
#     ├── SystemError
#     ├── TypeError
#     └── ValueError
```

### 捕获异常链

```python
try:
    value = function_a()
    result = function_b(value)
except Exception as e:
    print(f"发生错误：{e}")
    print(f"错误类型：{type(e).__name__}")
    if e.__cause__:
        print(f"原因：{e.__cause__}")
    if e.__context__:
        print(f"上下文：{e.__context__}")
```

## 自定义异常

### 基本自定义异常

```python
class AgeError(Exception):
    """自定义年龄异常"""
    pass

def check_age(age):
    if age < 0:
        raise AgeError("年龄不能为负数")
    elif age > 150:
        raise AgeError("年龄不能超过 150 岁")
    else:
        print(f"年龄有效：{age}")

try:
    check_age(200)
except AgeError as e:
    print(f"年龄错误：{e}")
```

### 带参数的自定义异常

```python
class AgeError(Exception):
    def __init__(self, message, age):
        self.age = age
        super().__init__(f"年龄错误：{message} (当前年龄：{age})")

def check_age(age):
    if age < 0:
        raise AgeError("年龄不能为负数", age)
    elif age > 150:
        raise AgeError("年龄不能超过 150 岁", age)

try:
    check_age(-5)
except AgeError as e:
    print(f"错误信息：{e}")
    print(f"年龄：{e.age}")
```

### 继承内置异常

```python
class InvalidAgeError(ArithmeticError):
    """无效年龄错误，继承自 ArithmeticError"""
    pass

class InvalidEmailError(ValueError):
    """无效邮箱错误，继承自 ValueError"""
    pass

def validate_age(age):
    if not isinstance(age, int):
        raise InvalidAgeError("年龄必须是整数")
    if age < 0 or age > 150:
        raise InvalidAgeError(f"年龄必须在 0-150 之间，当前：{age}")

def validate_email(email):
    if "@" not in email:
        raise InvalidEmailError("邮箱必须包含@符号")
    if "." not in email:
        raise InvalidEmailError("邮箱必须包含点号")
```

## 异常处理最佳实践

### 1. 只捕获你知道如何处理的异常

```python
# 好的做法
def divide_numbers(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        print("错误：除数不能为零")
        return None

# 不好的做法 - 捕获所有异常但不做任何处理
try:
    result = some_operation()
except:
    pass  # 不要这样做！会隐藏真正的错误
```

### 2. 提供有用的错误信息

```python
# 好的做法
try:
    user = get_user_from_db(user_id)
except UserNotFoundError as e:
    print(f"用户未找到：{user_id}")
except DatabaseError as e:
    print(f"数据库错误：{e}")

# 不好的做法
try:
    user = get_user_from_db(user_id)
except Exception as e:
    print("出错了")  # 没有提供任何信息
```

### 3. 在合适的层次处理异常

```python
# 在业务逻辑层处理业务异常
def process_order(order_id):
    try:
        order = get_order(order_id)
        order.process_payment()
        order.ship()
        return order
    except PaymentFailedError:
        log_error("支付失败")
        return None
    except ShipmentFailedError:
        log_error("发货失败")
        return None

# 在应用层处理系统异常
try:
    result = process_order(order_id)
except (DatabaseError, NetworkError) as e:
    log_system_error(e)
    # 返回默认值或重试
```

### 4. 使用日志记录异常

```python
import logging

logging.basicConfig(level=logging.ERROR)

try:
    result = some_operation()
except Exception as e:
    logging.error(f"操作失败：{e}", exc_info=True)
    # exc_info=True 会打印完整的堆栈跟踪
```

### 5. 避免在 except 中抛出新的异常

```python
# 不好的做法
try:
    some_operation()
except Exception as e:
    raise RuntimeError("操作失败") from e

# 好的做法
try:
    some_operation()
except Exception as e:
    # 记录原始异常，然后处理
    log_error(f"操作失败：{e}", exc_info=True)
    return default_value
```

## 学习要点

- ✅ try-except 用于捕获和处理异常
- ✅ else 在无异常时执行
- ✅ finally 总是执行（用于清理资源）
- ✅ 可以捕获特定异常或异常类型
- ✅ 自定义异常提供更多信息
- ✅ 遵循异常处理最佳实践

## 注意事项

- ⚠️ 不要捕获所有异常（Exception 或*）而不处理
- ⚠️ 捕获更具体的异常类型
- ⚠️ 在 except 中提供有用的错误信息
- ⚠️ 使用 finally 或上下文管理器清理资源
- ⚠️ 避免在 except 中抛出新的异常

## 下一步计划

第 1 周和第 2 周的基础阶段已完成！接下来我们将进入阶段 2：编码规范与最佳实践，包括：

- PEP 8 规范概述
- 命名约定详解
- 代码布局与缩进
- 注释与文档字符串规范
- 导入语句最佳实践
