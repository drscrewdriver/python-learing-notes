# Mock与补丁技术

## unittest.mock 核心概念

### Mock 对象基础

```python
from unittest.mock import Mock

# 创建 Mock
mock_obj = Mock()

# 设置返回值
mock_obj.method.return_value = 42

# 调用方法
result = mock_obj.method()
print(result)  # 42

# 链式调用
mock_obj.get_data.return_value.upper.return_value = "TEST"

# 检查调用
mock_obj.method.assert_called_once()
mock_obj.method.assert_called_with(arg1, arg2)
```

### MagicMock

```python
from unittest.mock import MagicMock

# 支持所有魔术方法
mock_obj = MagicMock()

# 支持上下文管理器
mock_obj.__enter__.return_value = mock_obj
mock_obj.__exit__.return_value = None

# 支持迭代
mock_obj.__iter__.return_value = [1, 2, 3]

# 支持索引
mock_obj[0].return_value = 'first'
```

## Mock 的四种类型

### 1. Mock

```python
from unittest.mock import Mock

mock = Mock()
mock.some_method.return_value = "result"
mock.name = "test"
```

### 2. MagicMock

```python
from unittest.mock import MagicMock

mock = MagicMock()
mock[0] = "index"      # 支持索引
mock + 10              # 支持运算符
with mock: pass        # 支持上下文管理器
```

### 3. NonCallableMock

```python
from unittest.mock import NonCallableMock

mock = NonCallableMock()
# 不能调用
# mock()  # AttributeError
```

### 4. DelegateMock

```python
from unittest.mock import DelegateMock

original = {"key": "value"}
mock = DelegateMock(original)
mock["new_key"] = "new_value"  # 影响原对象
```

## patch 使用

### 1. patch 作为装饰器

```python
from unittest.mock import patch

@patch('module.ClassName')
def test_with_patch(mock_class):
    instance = mock_class.return_value
    instance.method.return_value = 42
    # 测试代码

@patch('module.func_name')
@patch('module.ClassName')
def test_multiple_patches(mock_class, mock_func):
    # 多个 patch
    pass
```

### 2. patch 作为上下文管理器

```python
from unittest.mock import patch

def test_with_context():
    with patch('module.ClassName') as mock_class:
        instance = mock_class.return_value
        instance.method.return_value = 42
        # 测试代码
    
    # 自动恢复
```

### 3. patch.object

```python
from unittest.mock import patch

class MyClass:
    attribute = "original"
    
    def method(self):
        return "original"

def test_patch_object():
    with patch.object(MyClass, 'attribute', 'mocked'):
        assert MyClass.attribute == 'mocked'
    
    # 自动恢复
```

### 4. patch.dict

```python
from unittest.mock import patch

import os

def test_patch_dict():
    with patch.dict(os.environ, {'NEW_VAR': 'value'}):
        assert os.environ['NEW_VAR'] == 'value'
    
    # 自动恢复
```

## Mock 验证

### 1. assert_called

```python
mock = Mock()
mock.method(1, 2, key='value')

# 检查是否被调用
mock.method.assert_called()
mock.method.assert_called_once()

# 检查调用参数
mock.method.assert_called_with(1, 2, key='value')
mock.method.assert_called_once_with(1, 2, key='value')

# 检查调用次数
mock.method.assert_called()
assert mock.method.call_count == 1

# 获取调用信息
calls = mock.method.call_args_list
last_call = mock.method.call_args
```

### 2. side_effect

```python
from unittest.mock import Mock

# 返回一系列值
mock = Mock()
mock.side_effect = [1, 2, 3]

print(mock())  # 1
print(mock())  # 2
print(mock())  # 3
# print(mock())  # StopIteration

# 异常
mock = Mock()
mock.side_effect = ValueError("Error message")
# mock()  # raises ValueError

# 函数
def side_effect_func(*args, **kwargs):
    return sum(args)

mock = Mock(side_effect=side_effect_func)
print(mock(1, 2, 3))  # 6
```

### 3. configure_mock

```python
mock = Mock()
mock.configure_mock(
    return_value=42,
    side_effect=None,
    other_attr='value'
)
```

## pytest-mock 插件

### 1. mocker fixture

```python
def test_with_mocker(mocker):
    mock_obj = mocker.Mock()
    mock_obj.method.return_value = 42
    
    # 自动验证
    mock_obj.method.assert_called_once()
```

### 2. mocker.patch

```python
def test_mocker_patch(mocker):
    mock = mocker.patch('module.ClassName')
    mock.return_value.method.return_value = 42
```

### 3. mocker.spy

```python
def test_mocker_spy(mocker):
    obj = MyClass()
    spy = mocker.spy(obj, 'method')
    
    obj.method(1, 2)
    
    spy.assert_called_once_with(1, 2)
    # 原方法仍被执行
```

### 4. mocker.mock_return

```python
def test_mocker_return(mocker):
    mock = mocker.MagicMock()
    mock.method.return_value = 42
```

## 实战示例

### 1. 数据库连接 Mock

```python
from unittest.mock import Mock, patch

def get_user_from_db(user_id):
    conn = connect_to_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))
    return cursor.fetchone()

def test_get_user_from_db(mocker):
    # Mock 数据库连接
    mock_conn = mocker.Mock()
    mock_cursor = mocker.Mock()
    
    mock_conn.cursor.return_value = mock_cursor
    mock_cursor.fetchone.return_value = (1, 'Alice')
    
    mocker.patch('db.connect_to_db', return_value=mock_conn)
    
    user = get_user_from_db(1)
    
    assert user == (1, 'Alice')
    mock_conn.cursor.assert_called_once()
    mock_cursor.execute.assert_called_once_with(
        "SELECT * FROM users WHERE id = ?", (1,)
    )
```

### 2. HTTP 请求 Mock

```python
import requests
from unittest.mock import Mock, patch

def get_user_data(user_id):
    response = requests.get(f'https://api.example.com/users/{user_id}')
    return response.json()

def test_get_user_data(mocker):
    mock_response = mocker.Mock()
    mock_response.json.return_value = {'id': 1, 'name': 'Alice'}
    mock_response.status_code = 200
    
    mocker.patch('requests.get', return_value=mock_response)
    
    data = get_user_data(1)
    
    assert data == {'id': 1, 'name': 'Alice'}
```

### 3. 外部服务 Mock

```python
from unittest.mock import Mock, patch
import stripe

def process_payment(user_id, amount):
    # 调用外部支付服务
    stripe.PaymentIntent.create(
        amount=amount,
        currency='usd',
        customer=user_id
    )
    return True

def test_process_payment(mocker):
    mock_payment = mocker.Mock()
    mock_payment.id = 'pi_123'
    
    mock_stripe = mocker.Mock()
    mock_stripe.PaymentIntent.create.return_value = mock_payment
    
    mocker.patch('stripe.PaymentIntent', mock_stripe)
    
    result = process_payment('cus_123', 1000)
    
    assert result is True
    mock_stripe.PaymentIntent.create.assert_called_once()
```

### 4. 文件操作 Mock

```python
from unittest.mock import patch, mock_open
import json

def load_config(path):
    with open(path, 'r') as f:
        return json.load(f)

def test_load_config(mocker):
    mock_data = '{"key": "value"}'
    mocker.patch('builtins.open', mock_open(read_data=mock_data))
    
    config = load_config('config.json')
    
    assert config == {"key": "value"}
```

### 5. 时间相关 Mock

```python
from unittest.mock import patch
from datetime import datetime

def get_current_time():
    return datetime.now().strftime("%Y-%m-%d")

def test_get_current_time(mocker):
    fake_time = mocker.Mock()
    fake_time.strftime.return_value = "2024-01-01"
    
    mocker.patch('datetime.datetime.now', return_value=fake_time)
    
    result = get_current_time()
    
    assert result == "2024-01-01"
```

### 6. 异步函数 Mock

```python
import asyncio
from unittest.mock import AsyncMock, Mock

async def fetch_data():
    return "data"

async def process():
    result = await fetch_data()
    return result.upper()

def test_process(mocker):
    mock_fetch = AsyncMock()
    mock_fetch.return_value = "data"
    
    mocker.patch('module.fetch_data', mock_fetch)
    
    loop = asyncio.new_event_loop()
    result = loop.run_until_complete(process())
    
    assert result == "DATA"
```

## 最佳实践

### 1. 保持测试独立

```python
# ✓ 每个测试清理 mock
def test_with_cleanup(mocker):
    mock_obj = mocker.Mock()
    try:
        # 测试代码
        pass
    finally:
        # 清理
        mock_obj.reset_mock()
```

### 2. 避免过度 Mock

```python
# ✗ 过度 Mock - 测试与实现耦合
def test_calculation(mocker):
    mock_add = mocker.patch('math.add')
    mock_multiply = mocker.patch('math.multiply')
    # ... 大量 mock

# ✓ 关注行为而非实现
def test_calculation():
    result = calculate(expression)
    assert result == expected
```

### 3. 使用命名断言

```python
# ✓ 有助于调试
mock.method.assert_called_once_with(
    *expected_args, 
    **expected_kwargs,
    msg="Expected method called with specific arguments"
)
```

### 4. Mock 应该返回真实类型

```python
# ✓ 返回正确的类型
mock_db.query.return_value = []  # 返回列表，不是 Mock
mock_file.read.return_value = ""  # 返回字符串

# ✗ 返回 Mock
mock_db.query.return_value  # 这是一个 Mock 对象
```
