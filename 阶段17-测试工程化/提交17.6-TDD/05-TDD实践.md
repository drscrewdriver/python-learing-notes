# TDD 实践

## TDD 三定律

1. **第一条定律**: 在编写无法通过单元测试之前，不允许编写任何生产代码
2. **第二条定律**: 只允许编写一个刚好失败的单元测试
3. **第三条定律**: 只允许编写刚好能让测试通过的生产代码

## TDD 循环

```
┌─────────────────────────────────────────────────────────┐
│  Red (失败)  →  Green (通过)  →  Refactor (重构)       │
└─────────────────────────────────────────────────────────┘
        ↑                                             │
        └─────────────────────────────────────────────┘
```

### 1. Red (失败)

```python
# 编写失败的测试
def test_add():
    assert add(1, 2) == 3
    # NameError: name 'add' is not defined
```

### 2. Green (通过)

```python
# 编写简单的通过代码
def add(a, b):
    return 3  # 刚好通过测试
```

### 3. Refactor (重构)

```python
# 重构代码
def add(a, b):
    return a + b  # 正确的实现
```

## TDD 实战示例

### 示例 1: 简单函数

#### Step 1: Red

```python
# tests/test_add.py
def test_add():
    assert add(1, 2) == 3
```

运行测试:
```bash
pytest tests/test_add.py
# NameError: name 'add' is not defined
```

#### Step 2: Green

```python
# myapp/math.py
def add(a, b):
    return 3
```

运行测试:
```bash
pytest tests/test_add.py
# ✓ PASSED
```

#### Step 3: Refactor

```python
# myapp/math.py
def add(a, b):
    return a + b
```

运行所有测试:
```bash
pytest
# ✓ PASSED
```

### 示例 2: 类设计

#### Step 1: Red

```python
# tests/test_calculator.py
def test_calculator_add():
    calc = Calculator()
    assert calc.add(1, 2) == 3
```

#### Step 2: Green

```python
# myapp/calculator.py
class Calculator:
    def add(self, a, b):
        return 3
```

#### Step 3: Refactor

```python
# myapp/calculator.py
class Calculator:
    def add(self, a, b):
        return a + b
    
    def subtract(self, a, b):
        return a - b
    
    def multiply(self, a, b):
        return a * b
    
    def divide(self, a, b):
        if b == 0:
            raise ValueError("Cannot divide by zero")
        return a / b
```

### 示例 3: 复杂业务逻辑

#### 需求: 电商折扣系统

#### Step 1: Red

```python
# tests/test_discount.py
def test_discount_calculation():
    cart = Cart([
        Item('Apple', 10, 3),
        Item('Banana', 5, 5),
    ])
    
    assert cart.total() == 55  # 10*3 + 5*5
    assert cart.discount() == 5  # 10% for > 50
    assert cart.final_total() == 50
```

#### Step 2: Green (最小实现)

```python
# myapp/ecommerce.py
class Item:
    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity

class Cart:
    def __init__(self, items):
        self.items = items
    
    def total(self):
        return 55  # 硬编码
    
    def discount(self):
        return 5
    
    def final_total(self):
        return 50
```

#### Step 3: Refactor (逐步优化)

```python
# myapp/ecommerce.py
class Item:
    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity
    
    @property
    def amount(self):
        return self.price * self.quantity

class Cart:
    def __init__(self, items):
        self.items = items
    
    def total(self):
        return sum(item.amount for item in self.items)
    
    def discount(self):
        total = self.total()
        if total > 100:
            return total * 0.2  # 20%
        elif total > 50:
            return total * 0.1  # 10%
        return 0
    
    def final_total(self):
        return self.total() - self.discount()
```

## TDD 最佳实践

### 1. 测试命名

```python
# ✓ 推荐
def test_calculate_total_when_items_empty_returns_zero():
    cart = Cart([])
    assert cart.total() == 0

def test_calculate_total_with_single_item():
    cart = Cart([Item('Apple', 10, 2)])
    assert cart.total() == 20

def test_calculate_discount_when_total_over_100():
    cart = Cart([Item('Apple', 100, 2)])
    assert cart.discount() == 40  # 20%

# ✗ 不推荐
def test1():
    # 无意义的命名
    pass

def test_calculate():
    # 太泛泛
    pass
```

### 2. 测试粒度

```python
# ✓ 细粒度测试
def test_add_positive_numbers():
    assert add(1, 2) == 3

def test_add_negative_numbers():
    assert add(-1, -2) == -3

def test_add_mixed_numbers():
    assert add(-1, 2) == 1

# ✗ 粗粒度测试
def test_add_all_cases():
    assert add(1, 2) == 3
    assert add(-1, -2) == -3
    assert add(-1, 2) == 1
    # 一个测试失败，不知道哪个具体失败
```

### 3. 测试数据

```python
# ✓ 使用Fixture
@pytest.fixture
def sample_cart():
    return Cart([
        Item('Apple', 10, 2),
        Item('Banana', 5, 3),
    ])

def test_total_with_fixture(sample_cart):
    assert sample_cart.total() == 35

# ✗ 在每个测试中重复代码
def test_total():
    cart = Cart([Item('Apple', 10, 2), Item('Banana', 5, 3)])
    assert cart.total() == 35

def test_discount():
    cart = Cart([Item('Apple', 10, 2), Item('Banana', 5, 3)])
    assert cart.discount() == 3  # 10%
```

### 4. 参数化测试

```python
import pytest

@pytest.mark.parametrize("a,b,expected", [
    (1, 2, 3),
    (2, 3, 5),
    (3, 5, 8),
    (-1, 1, 0),
])
def test_add(a, b, expected):
    assert add(a, b) == expected

@pytest.mark.parametrize("price,quantity,amount", [
    (10, 2, 20),
    (5, 3, 15),
    (0, 5, 0),
])
def test_item_amount(price, quantity, amount):
    item = Item('Apple', price, quantity)
    assert item.amount == amount
```

### 5. 测试边界条件

```python
def test_divide_by_zero():
    with pytest.raises(ZeroDivisionError):
        divide(10, 0)

def test_empty_list():
    assert sum([]) == 0

def test_single_element():
    assert sum([1]) == 1

def test_large_numbers():
    assert add(10**6, 10**6) == 2 * 10**6
```

## pytest + TDD 工作流

### 1. 文件组织

```
project/
├── src/
│   └── myapp/
│       ├── __init__.py
│       ├── math.py
│       └── calculator.py
├── tests/
│   ├── __init__.py
│   ├── test_math.py
│   └── test_calculator.py
├── pyproject.toml
└── pytest.ini
```

### 2. pytest.ini 配置

```ini
[pytest]
addopts = -v --tb=short
testpaths = tests
python_files = test_*.py
python_classes = Test*
python_functions = test_*
```

### 3. 自动运行测试

```bash
# 第一次运行
pytest

# 重跑失败的测试
pytest -x

# TDD 循环
# Red → Green → Refactor → Test
```

### 4. TDD 循环脚本

```bash
#!/bin/bash
# tdd.sh

echo "Running tests..."
pytest -x -v

if [ $? -eq 0 ]; then
    echo "All tests passed! Refactoring..."
    # 重构代码
else
    echo "Tests failed. Write production code..."
    # 编写代码
fi
```

## TDD 与代码质量

### 1. 代码可测试性

```python
# ✓ 可测试的代码
class EmailService:
    def send_email(self, to, subject, body):
        # 可以 easily mock
        pass

# ✗ 不可测试的代码
class EmailService:
    def send_email(self, to, subject, body):
        # 内部创建 HTTP 连接，难以测试
        requests.post(...)
```

### 2. 依赖注入

```python
# ✓ 使用依赖注入
class UserService:
    def __init__(self, database, cache):
        self.database = database
        self.cache = cache
    
    def get_user(self, user_id):
        # 可以 easily test
        pass

# ✗ 硬编码依赖
class UserService:
    def __init__(self):
        self.database = Database()  # 难以测试
        self.cache = Cache()
```

### 3. 单一职责

```python
# ✓ 单一职责 - 易于测试
class Cart:
    def __init__(self, items):
        self.items = items
    
    def total(self):
        return sum(item.price * item.quantity for item in items)

class DiscountCalculator:
    def calculate(self, total):
        if total > 100:
            return total * 0.2
        return 0

# ✗ 多重职责 - 难以测试
class Cart:
    def __init__(self, items):
        self.items = items
    
    def total(self):
        return sum(item.price * item.quantity for item in items)
    
    def calculate_discount(self):
        # 混合了多个职责
        total = self.total()
        if total > 100:
            return total * 0.2
        return 0
```

## TDD 模式

### 1. 示例 - 幸运数字生成器

#### 需求: 生成 1-100 的幸运数字

```python
# tests/test_lucky_number.py
import pytest
from myapp.lucky import generate_lucky_number

def test_generate_lucky_number_returns_int():
    result = generate_lucky_number()
    assert isinstance(result, int)

def test_generate_lucky_number_in_range():
    result = generate_lucky_number()
    assert 1 <= result <= 100

def test_generate_lucky_number_not_constant():
    results = [generate_lucky_number() for _ in range(100)]
    assert len(set(results)) > 1  # 至少有两个不同的数字
```

```python
# myapp/lucky.py
import random

def generate_lucky_number():
    return random.randint(1, 100)
```

### 2. 示例 - 文本解析器

#### 需求: 解析 "key: value" 格式

```python
# tests/test_parser.py
import pytest
from myapp.parser import parse_line

def test_parse_valid_line():
    result = parse_line("name: John")
    assert result == ("name", "John")

def test_parse_line_with_spaces():
    result = parse_line("  name  :  John  ")
    assert result == ("name", "John")

def test_parse_invalid_line():
    with pytest.raises(ValueError):
        parse_line("invalid line")

def test_parse_empty_line():
    with pytest.raises(ValueError):
        parse_line("")
```

```python
# myapp/parser.py
def parse_line(line):
    if not line or ':' not in line:
        raise ValueError("Invalid line format")
    
    key, value = line.split(':', 1)
    return key.strip(), value.strip()
```

### 3. 示例 - 身份证验证

```python
# tests/test_id_validation.py
import pytest
from myapp.id_validator import validate_id

def test_validate_valid_id():
    assert validate_id("110101199001011234") is True

def test_validate_invalid_length():
    assert validate_id("123456") is False

def test_validate_invalid_checksum():
    assert validate_id("110101199001011235") is False
```

```python
# myapp/id_validator.py
def validate_id(id_number):
    if len(id_number) != 18:
        return False
    
    # 简化实现
    weights = [7, 9, 10, 5, 8, 4, 2, 1, 6, 3, 7, 9, 10, 5, 8, 4, 2]
    check_codes = '10X98765432'
    
    total = sum(int(id_number[i]) * weights[i] for i in range(17))
    check_code = check_codes[total % 11]
    
    return id_number[-1].upper() == check_code
```

## TDD 与重构

### 1. 重构原则

- **不改变行为**: 重构前后行为一致
- **小步快跑**: 每次小范围重构
- **频繁测试**: 每次重构后运行测试

### 2. 重构示例

```python
# 重构前
class Cart:
    def __init__(self, items):
        self.items = items
    
    def total(self):
        total = 0
        for item in self.items:
            total += item.price * item.quantity
        return total

# 重构后
class Cart:
    def __init__(self, items):
        self.items = items
    
    def total(self):
        return sum(item.price * item.quantity for item in self.items)
```

## TDD 与测试策略

### 1. 测试金字塔

```
         /\
        /  \      E2E Tests (少)
       /____\
      /      \    Integration Tests (中)
     /________\
    /          \  Unit Tests (多)
   /____________\
```

### 2. 测试类型比例

```
[Unit] [Integration] [E2E]
   70%      20%        10%
```

### 3. 测试速度

```
Unit Tests:      < 10ms    (快速)
Integration Tests: < 1s    (中速)
E2E Tests:       > 10s     (慢速)
```

## TDD 与持续集成

### 1. CI/CD 集成

```yaml
# .github/workflows/tdd.yml
name: TDD Pipeline

on: [push, pull_request]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      
      - name: Set up Python
        uses: actions/setup-python@v2
        with:
          python-version: 3.11
      
      - name: Install dependencies
        run: |
          pip install pytest pytest-cov
          pip install -e .
      
      - name: Run TDD tests
        run: |
          pytest -v --tb=short
      
      - name: Check coverage
        run: |
          coverage run -m pytest
          coverage report --fail-under=80
```

### 2. Pre-commit Hook

```yaml
# .pre-commit-config.yaml
repos:
  - repo: local
    hooks:
      - id: pytest
        name: Run tests
        entry: pytest
        language: system
        pass_filenames: false
```

## TDD 与代码文档

### 1. 测试即文档

```python
# tests/test_calculator.py
def test_addition():
    """测试加法功能"""
    calc = Calculator()
    assert calc.add(1, 2) == 3

def test_subtraction():
    """测试减法功能"""
    calc = Calculator()
    assert calc.subtract(5, 3) == 2

def test_multiplication():
    """测试乘法功能"""
    calc = Calculator()
    assert calc.multiply(3, 4) == 12
```

### 2. README 示例

```markdown
# 计算器示例

## 功能

- 加法: `1 + 2 = 3`
- 减法: `5 - 3 = 2`
- 乘法: `3 × 4 = 12`
- 除法: `10 ÷ 2 = 5`

## 使用

```python
from calculator import Calculator

calc = Calculator()
print(calc.add(1, 2))  # 3
```
```

## TDD 常见问题

### 1. 测试太多/太少

```python
# ✓ 平衡的测试
@pytest.mark.parametrize("a,b,expected", [
    (1, 2, 3),    # 正常
    (-1, 1, 0),   # 边界
    (0, 0, 0),    # 边界
    (1000, 2000, 3000),  # 大数
])
def test_add(a, b, expected):
    assert add(a, b) == expected
```

### 2. 测试耦合

```python
# ✗ 测试耦合
def test_create_user():
    # 创建用户
    pass

def test_get_user():
    # 假设用户已创建
    pass

# ✓ 测试独立
def test_create_user():
    # 创建用户
    pass

def test_get_user():
    # 创建自己的用户
    pass
```

### 3. 测试维护

```python
# ✓ 测试易于维护
@pytest.fixture
def sample_user():
    return User(name='Alice', email='alice@example.com')

def test_user_name(sample_user):
    assert sample_user.name == 'Alice'

def test_user_email(sample_user):
    assert sample_user.email == 'alice@example.com'
```

## TDD 成功指标

1. **测试覆盖率**: 80%+
2. **测试通过率**: 100%
3. **代码质量**: 高内聚，低耦合
4. **可维护性**: 易于理解和修改
5. **可测试性**: 易于编写测试

## TDD 实践建议

1. **从小开始**: 先写简单的测试
2. **持续集成**: 每次提交运行测试
3. **代码审查**: 审查测试代码
4. **定期重构**: 保持代码清洁
5. **记录收益**: 记录 TDD 带来的改进
