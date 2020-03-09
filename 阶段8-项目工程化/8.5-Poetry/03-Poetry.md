# Poetry 依赖管理

## 安装 Poetry

```bash
# Windows
curl -sS https://install.python-poetry.org | python -

# Linux/Mac
curl -sSL https://install.python-poetry.org | python3 -

# 验证安装
poetry --version
```

## 创建项目

```bash
# 创建新项目
poetry new myproject
cd myproject

# 或使用模板
poetry init
```

## 依赖管理

```bash
# 添加依赖
poetry add requests

# 添加开发依赖
poetry add --dev pytest

# 更新依赖
poetry update

# 移除依赖
poetry remove requests

# 导出依赖
poetry export -o requirements.txt
```

## 虚拟环境

```bash
# 激活虚拟环境
poetry shell

# 运行命令
poetry run pytest

# 运行脚本
poetry run python script.py
```

## pyproject.toml 配置

```toml
[tool.poetry]
name = "myproject"
version = "0.1.0"
description = "My Project"
authors = ["Your Name <your@email.com>"]

[tool.poetry.dependencies]
python = "^3.8"
requests = "^2.28.0"
flask = "^2.0.0"

[tool.poetry.dev-dependencies]
pytest = "^7.0.0"
black = "^22.0.0"

[build-system]
requires = ["poetry-core"]
build-backend = "poetry.core.masonry.api"
```

## 最佳实践

1. 使用 Poetry 管理虚拟环境
2. 使用 pyproject.toml 锁定依赖版本
3. 使用 poetry.lock 确保依赖一致性
4. 使用 scripts 定义常用命令
