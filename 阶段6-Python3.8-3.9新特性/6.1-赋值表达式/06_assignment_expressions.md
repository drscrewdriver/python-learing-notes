# 赋值表达式

## 什么是赋值表达式

赋值表达式（`:=`）是 Python 3.8 引入的新特性，允许在表达式中进行赋值：

```python
# 传统写法
name = "Alice"
print(f"Hello, {name}")

# 使用赋值表达式
print(f"Hello, {name := "Alice"}")  # 输出：Hello, Alice
```

## 在条件表达式中使用

```python
# 传统写法
if user := get_user(1):
    print(f"User: {user.name}")

# 赋值表达式
if (user := get_user(1)):
    print(f"User: {user.name}")
```

## 在循环中使用

```python
# 传统写法
for line in file:
    if name := line.split(":")[0]:
        print(f"Name: {name}")

# 赋值表达式
for line in file:
    if (name := line.split(":")[0]):
        print(f"Name: {name}")
```

## 实际应用场景

### 1. Web 爬虫

```python
import requests

def scrape_url(url):
    response = requests.get(url)
    if (text := response.text):
        print(f"Got {len(text)} bytes from {url}")
        return text
    return None
```

### 2. 配置文件解析

```python
import configparser

config = configparser.ConfigParser()
config.read('config.ini')

# 传统写法
if 'database' in config:
    if 'host' in config['database']:
        host = config['database']['host']

# 使用赋值表达式
if ('database' in config and (host := config['database'].get('host'))):
    print(f"Database host: {host}")
```

## 注意事项

- 赋值表达式只能在表达式上下文中使用
- 不能在语句中使用（如单独的赋值语句）
- 在函数参数中可以使用

```python
# 正确
def process(value, default := "N/A"):
    if (value := get_value()) is None:
        return default
    return value

# 错误
x := 1  # 这只是一个赋值语句
```

## 总结

赋值表达式使代码更简洁，特别是在条件表达式和循环中。
