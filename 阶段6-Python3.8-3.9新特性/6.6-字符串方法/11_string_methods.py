# 11_string_methods.py - 字符串方法示例

# 新字符串方法
url = "https://example.com/path"
url = url.removeprefix("https://").removesuffix("/path")
# "example.com"

# URL 处理
def clean_url(url: str) -> str:
    return url.removeprefix("https://").removesuffix("/api")

# 文件路径处理
path = "/home/user/file.txt"
name = path.removesuffix(".txt")  # "/home/user/file"

print("字符串方法示例完成")
