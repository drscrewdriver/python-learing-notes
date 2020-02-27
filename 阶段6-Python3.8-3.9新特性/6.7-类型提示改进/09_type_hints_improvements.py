# 09_type_hints_improvements.py - 类型提示改进示例

# 类型别名
MyList = list[str]
MyDict = dict[str, int]

# 联合类型
from typing import Union

def process(value: Union[int, str]) -> str:
    if isinstance(value, int):
        return str(value)
    return value.upper()

# 配置类
from typing import Union, Optional

class Config:
    host: str
    port: Union[int, str]
    timeout: Optional[int] = None

# API 响应
def get_user(user_id: int) -> Union[dict, None]:
    # 返回用户信息或 None
    pass

print("类型提示改进示例完成")
