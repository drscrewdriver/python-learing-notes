# Docker 基础

## Dockerfile 常用指令

### 基础指令

```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
EXPOSE 8000
CMD ["python", "app.py"]
```

### 实战示例

```dockerfile
FROM python:3.11-slim
WORKDIR /app
RUN apt-get update && apt-get install -y gcc && rm -rf /var/lib/apt/lists/*
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
RUN useradd -m appuser && chown -R appuser:appuser /app
USER appuser
EXPOSE 8000
HEALTHCHECK --interval=30s --timeout=10s --start-period=5s --retries=3 \
    CMD python -c "import urllib.request; urllib.request.urlopen('http://localhost:8000/health')" || exit 1
CMD ["gunicorn", "app:app", "-b", "0.0.0.0:8000", "-w", "4"]
```

### docker-compose.yml

```yaml
version: '3.8'
services:
  web:
    build: .
    ports:
      - "8000:8000"
    environment:
      - FLASK_ENV=production
    depends_on:
      - db
    networks:
      - app-network
  db:
    image: postgres:15
    environment:
      - POSTGRES_USER=user
      - POSTGRES_PASSWORD=password
      - POSTGRES_DB=mydb
    volumes:
      - postgres-data:/var/lib/postgresql/data
    networks:
      - app-network
networks:
  app-network:
    driver: bridge
volumes:
  postgres-data:
```

## 构建和运行

### 构建镜像

```bash
docker build -t myapp:1.0.0 .
docker build -f Dockerfile.prod -t myapp:prod .
```

### 运行容器

```bash
docker run -d -p 8000:8000 --name myapp myapp:1.0.0
docker run -d -p 8000:8000 -v $(pwd)/data:/app/data --name myapp myapp:1.0.0
```

### 常用命令

```bash
docker ps
docker logs myapp
docker exec -it myapp /bin/bash
docker stop myapp
docker rm myapp
```
