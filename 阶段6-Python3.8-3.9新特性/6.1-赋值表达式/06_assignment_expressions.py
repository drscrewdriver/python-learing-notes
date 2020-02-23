# 06_assignment_expressions.py - 赋值表达式示例

# 赋值表达式基础
name = "Alice"
print(f"Hello, {name}")

# 在表达式中使用赋值
print(f"Hello, {name := "Bob"}")  # 输出：Hello, Bob

# 在条件表达式中使用
def get_user(user_id):
    return f"User {user_id}"

if (user := get_user(1)):
    print(f"User: {user}")

# 在循环中使用
for line in ["name: Alice", "age: 25"]:
    if (name := line.split(":")[0]):
        print(f"Name: {name}")

# Web 爬虫示例
import requests

def scrape_url(url):
    response = requests.get(url)
    if (text := response.text):
        print(f"Got {len(text)} bytes from {url}")
        return text
    return None

# 配置文件解析示例
import configparser

config = configparser.ConfigParser()
config.read('config.ini')

if ('database' in config and (host := config['database'].get('host'))):
    print(f"Database host: {host}")

# 函数参数中的默认值
def process(value, default := "N/A"):
    if (value := get_value()) is None:
        return default
    return value

print("赋值表达式示例完成")
