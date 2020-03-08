# requirements.txt 使用指南

## 创建 requirements.txt

```bash
# 导出当前环境的依赖
pip freeze > requirements.txt

# 或只导出生产依赖
pip freeze --exclude-editable > requirements.txt
```

## requirements.txt 格式

```txt
# 基本格式
requests==2.28.1
flask>=2.0.0
numpy~=1.23.0

# 注释
# This is a comment
-r base.txt  # 包含其他 requirements 文件
```

## 安装依赖

```bash
# 安装所有依赖
pip install -r requirements.txt

# 安装到虚拟环境
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate      # Windows
pip install -r requirements.txt
```

## 最佳实践

1. 使用版本控制（== 或 >=）
2. 分离开发和生产依赖
3. 使用 requirements-dev.txt 管理开发依赖
4. 定期更新依赖版本
