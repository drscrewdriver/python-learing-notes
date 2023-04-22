# 53_error_location.py - 错误位置示例

# 传统错误消息
try:
    x = [1, 2, 3
except SyntaxError as e:
    print(f"Error: {e}")

# 细粒度错误位置
def process(data):
    result = []
    for item in data:
        if item > 10:
            result.append(item * 2)
        else:
            result.append(item)
    return result

print("错误位置示例完成")
