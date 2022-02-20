# 15_union_types.py - 联合类型运算符示例

# 联合类型
from typing import Union

def process(value: Union[int, str]) -> str:
    if isinstance(value, int):
        return str(value)
    return value.upper()

# 使用 | 运算符
def process_new(value: int | str) -> str:
    if isinstance(value, int):
        return str(value)
    return value.upper()

# 函数参数
def greet(name: str | None):
    if name:
        print(f"Hello, {name}")

# 返回类型
def get_user(user_id: int) -> User | None:
    ...

print("联合类型运算符示例完成")
