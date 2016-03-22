# 15_exception_handling.py - 异常处理基础示例

# 基本异常处理
try:
    result = 10 / 0
except ZeroDivisionError:
    print("除零错误!")
except Exception as e:
    print(f"其他错误：{e}")
else:
    print(f"结果是：{result}")
finally:
    print("清理代码执行")

# 多个异常
try:
    file = open("nonexistent.txt", "r")
    content = file.read()
except FileNotFoundError:
    print("文件不存在")
except PermissionError:
    print("权限不足")
except Exception as e:
    print(f"其他错误：{e}")
finally:
    file.close()

# 异常链
try:
    x = int("abc")
except ValueError as e:
    print(f"原始异常：{e}")
    raise RuntimeError("无法转换为整数") from e

# 自定义异常
class MyError(Exception):
    def __init__(self, message, code=400):
        self.message = message
        self.code = code
    def __str__(self):
        return f"[{self.code}] {self.message}"

try:
    raise MyError("无效输入", 400)
except MyError as e:
    print(e)

print("异常处理基础示例完成")
