# 56_type_system.py - 类型系统示例

from typing import TypeVar, Generic

T = TypeVar('T')

class Container(Generic[T]):
    def __init__(self, value: T):
        self.value = value

# 泛型使用
container = Container[int](42)
print(f"Container: {container.value}")

print("类型系统示例完成")
