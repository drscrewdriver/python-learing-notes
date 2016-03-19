# 09_while_loops.py - while 循环与循环控制示例

# 基本 while 循环
count = 0
while count < 5:
    print(count)
    count += 1

# while-else 语句
count = 0
while count < 3:
    print(count)
    count += 1
else:
    print("循环结束")

# 循环控制
number = 7
while number > 0:
    if number == 3:
        print("跳过 3")
        number -= 1
        continue
    print(number)
    number -= 1
else:
    print("循环结束")

# 使用标志位终止循环
running = True
while running:
    print("正在运行...")
    if running == False:
        break
    running = False

print("while 循环与循环控制示例完成")
