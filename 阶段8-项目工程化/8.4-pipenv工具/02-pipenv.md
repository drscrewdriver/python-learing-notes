# Pipenv 工具介绍

## 安装 Pipenv

```bash
pip install pipenv
```

## 创建项目

```bash
# 创建新项目
pipenv init

# 或使用模板
pipenv init -
```

## 依赖管理

```bash
# 安装依赖
pipenv install requests

# 开发依赖
pipenv install --dev pytest

# 卸载依赖
pipenv uninstall requests

# 导出依赖
pipenv lock
```

## 虚拟环境

```bash
# 激活虚拟环境
pipenv shell

# 运行命令
pipenv run pytest

# 运行脚本
pipenv run python script.py
```

## Pipfile 配置

```toml
[[source]]
name = "pypi"
url = "https://pypi.org/simple"
verify = true

[packages]
requests = "*"
flask = ">=2.0.0"

[dev-packages]
pytest = "*"
black = "*"

[scripts]
test = "pytest"
lint = "black --check .
```

## 最佳实践

1. 使用 Pipenv 管理虚拟环境
2. 使用 Pipfile.lock 锁定依赖版本
3. 分离开发和生产依赖
4. 使用 scripts 定义常用命令
