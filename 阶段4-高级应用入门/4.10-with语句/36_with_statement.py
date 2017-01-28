# 36_with_statement.py - with 语句示例

# 文件操作
with open('file.txt', 'r') as f:
    content = f.read()

# 使用多个上下文管理器
with open('input.txt', 'r') as infile, open('output.txt', 'w') as outfile:
    for line in infile:
        outfile.write(line.upper())

# 使用 as 别名
with open('data.txt') as f:
    data = f.read()

# 在 with 语句中使用变量
with Timer() as timer:
    result = compute()
    print(f"Result: {result}, Time: {timer.elapsed}")

# 嵌套 with 语句
with open('file1.txt') as f1, open('file2.txt') as f2:
    content1 = f1.read()
    content2 = f2.read()

print("with 语句示例完成")
