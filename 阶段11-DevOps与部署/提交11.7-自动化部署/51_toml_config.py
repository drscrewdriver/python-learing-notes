# 51_toml_config.py - TOML 配置示例

# 传统配置
from configparser import ConfigParser
config = ConfigParser()
config.read('config.ini')

# TOML 配置
from tomllib import load
with open("config.toml", "rb") as f:
    config = load(f)

# 项目配置示例
project_config = {
    "name": "myproject",
    "version": "0.1.0",
    "requires-python": ">=3.11"
}

# 数据库配置
db_config = {
    "host": "localhost",
    "port": 5432,
    "user": "admin",
    "password": "secret"
}

print("TOML 配置示例完成")
