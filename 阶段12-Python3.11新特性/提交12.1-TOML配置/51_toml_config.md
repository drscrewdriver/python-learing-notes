# TOML 配置文件支持

## 什么是 TOML 配置

TOML（Tom's Obvious, Minimal Language）是一种配置文件格式，Python 3.11 正式支持：

```python
# 传统写法
from configparser import ConfigParser
config = ConfigParser()
config.read('config.ini')

# TOML 配置
from tomllib import load
with open("config.toml", "rb") as f:
    config = load(f)
```

## 实际应用场景

### 1. 项目配置

```toml
# pyproject.toml
[project]
name = "myproject"
version = "0.1.0"
requires-python = ">=3.11"

[project.optional-dependencies]
dev = ["pytest", "black"]
```

### 2. 数据库配置

```toml
[database]
host = "localhost"
port = 5432
user = "admin"
password = "secret"
```

## 总结

TOML 配置使项目配置更简洁，与 Python 数据结构自然对应。
