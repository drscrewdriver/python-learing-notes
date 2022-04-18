# Docker 优化

## 多阶段构建

### 基础多阶段构建

```dockerfile
FROM python:3.11-slim AS builder
WORKDIR /build
COPY requirements.txt .
RUN pip install --no-cache-dir --target=/build/deps -r requirements.txt
FROM python:3.11-slim
WORKDIR /app
COPY --from=builder /build/deps /usr/local/lib/python3.11/site-packages/
COPY --from=builder /build/requirements.txt .
COPY . .
EXPOSE 8000
CMD ["python", "app.py"]
```

### 优化技巧

#### 1. 合并 RUN 命令

```dockerfile
RUN apt-get update && apt-get install -y gcc package1 \
    && rm -rf /var/lib/apt/lists/*
```

#### 2. 使用 .dockerignore

```dockerignore
.git __pycache__ venv/ tests/ .coverage
```

#### 3. 优化缓存

```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
```

#### 4. 精简基础镜像

```dockerfile
FROM python:3.11-alpine
RUN apk add --no-cache gcc musl-dev
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
```

## 实战优化示例

```dockerfile
FROM python:3.11-slim AS builder
WORKDIR /build
RUN apt-get update && apt-get install -y gcc && rm -rf /var/lib/apt/lists/*
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
FROM python:3.11-slim AS runtime
WORKDIR /app
RUN useradd -m appuser
COPY --from=builder /usr/local/lib/python3.11/site-packages /usr/local/lib/python3.11/site-packages
COPY --from=builder /usr/local/bin /usr/local/bin
COPY . .
RUN chown -R appuser:appuser /app
USER appuser
EXPOSE 8000
CMD ["gunicorn", "app:app", "-b", "0.0.0.0:8000", "-w", "4"]
```

## 最佳实践

1. 使用 .dockerignore 减少构建上下文
2. 合并 RUN 指令减少层数
3. 使用多阶段构建仅包含运行时依赖
4. 将不常变化的指令放在前面利用缓存
5. 使用具体版本的镜像
6. 运行非 root 用户
7. 添加健康检查
8. 在同一个 RUN 指令中清理临时文件

## CI/CD 集成

```yaml
name: Docker Build
on: [push]
jobs:
  build:
    runs-on: ubuntu-latest
    steps:
    - uses: actions/checkout@v3
    - name: Build Docker image
      run: docker build -t myapp:${{ github.sha }} .
    - name: Push to registry
      run: docker push myapp:${{ github.sha }}
```
