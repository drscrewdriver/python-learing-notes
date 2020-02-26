# 字符串方法

## 新字符串方法

Python 3.8+ 引入了几个新的字符串方法：

### str.removeprefix() 和 str.removesuffix()

```python
# 传统写法
url = "https://example.com/path"
url = url.replace("https://", "")
url = url.replace("/path", "")

# 使用新方法
url = "https://example.com/path"
url = url.removeprefix("https://").removesuffix("/path")
# "example.com"
```

## 实际应用场景

### 1. URL 处理

```python
def clean_url(url: str) -> str:
    return url.removeprefix("https://").removesuffix("/api")
```

### 2. 文件路径处理

```python
path = "/home/user/file.txt"
name = path.removesuffix(".txt")  # "/home/user/file"
```

## 总结

新的字符串方法使代码更简洁，特别是在处理 URL 和文件路径时。
