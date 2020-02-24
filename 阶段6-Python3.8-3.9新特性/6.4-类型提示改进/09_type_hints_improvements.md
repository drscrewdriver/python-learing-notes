# 类型提示改进

## 什么是类型提示改进

类型提示改进是 Python 3.8 引入的特性，包括：
1. 支持泛型类型提示
2. 支持类型别名
3. 支持联合类型

## 类型别名

```python
# 传统写法
List[str] = list

# 类型别名
MyList = list[str]
MyDict = dict[str, int]
```

## 联合类型

```python
from typing import Union

def process(value: Union[int, str]) -> str:
    if isinstance(value, int):
        return str(value)
    return value.upper()
```

## 实际应用场景

### 1. 配置类

```python
from typing import Union, Optional

class Config:
    host: str
    port: Union[int, str]
    timeout: Optional[int] = None
```

### 2. API 响应

```python
from typing import Union

def get_user(user_id: int) -> Union[dict, None]:
    # 返回用户信息或 None
    pass
```

## 总结

类型提示改进提高了代码的可读性和可维护性。
