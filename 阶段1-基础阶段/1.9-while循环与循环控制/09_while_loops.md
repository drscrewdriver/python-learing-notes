# while 循环与循环控制

## 学习目标

- 掌握 while 循环的基本语法
- 理解 while 循环与 for 循环的区别
- 学会使用无限循环和 break 语句
- 掌握循环中的 continue 和 pass 语句

## while 循环基础

while 循环在条件为真时重复执行代码块。

### 基本 while 循环

```python
count = 0
while count < 5:
    print(f"计数：{count}")
    count += 1

# 输出：
# 计数：0
# 计数：1
# 计数：2
# 计数：3
# 计数：4
```

### while 循环的陷阱

```python
# 忘记更新计数器会导致无限循环
count = 0
while count < 5:
    print(f"计数：{count}")
    # count += 1  # 忘记更新！

# 正确的写法
count = 0
while count < 5:
    print(f"计数：{count}")
    count += 1
```

### while 循环与 else

```python
count = 0
while count < 3:
    print(f"计数：{count}")
    count += 1
else:
    print("循环结束")

# 输出：
# 计数：0
# 计数：1
# 计数：2
# 循环结束

# else 块在循环因条件为假而正常结束时执行
# 如果循环被 break 中断，else 块不会执行
```

## 无限循环与 break

```python
# 使用 break 退出循环
while True:
    user_input = input("输入'quit'退出：")
    if user_input == "quit":
        break
    print(f"你输入了：{user_input}")

# 无限循环的其他应用场景
import time

# 等待操作完成
while not operation_completed:
    time.sleep(1)
    print("等待中...")

# 重试机制
max_attempts = 3
attempt = 0
while attempt < max_attempts:
    attempt += 1
    if connect_to_server():
        print("连接成功！")
        break
    else:
        print(f"连接失败，第{attempt}次尝试...")
else:
    print("所有尝试都失败了")
```

## while 循环与 continue

```python
# 跳过偶数
num = 0
while num < 10:
    num += 1
    if num % 2 == 0:
        continue
    print(f"奇数：{num}")

# 输出：1, 3, 5, 7, 9
```

## for 循环与 while 循环的比较

```python
# for 循环适合已知迭代次数的情况
for i in range(5):
    print(i)

# while 循环适合未知迭代次数的情况
import random
target = 5
count = 0
while True:
    count += 1
    guess = random.randint(1, 10)
    if guess == target:
        print(f"在第{count}次猜中了！")
        break
```

## while 循环的实际应用场景

### 用户输入验证

```python
def get_positive_number():
    while True:
        try:
            num = float(input("请输入一个正数："))
            if num > 0:
                return num
            else:
                print("请输入大于 0 的数字！")
        except ValueError:
            print("输入无效，请输入数字！")

# 使用
number = get_positive_number()
print(f"您输入的正数是：{number}")
```

### 文件读取

```python
def read_file_lines(filename):
    lines = []
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            while True:
                line = f.readline()
                if not line:
                    break
                lines.append(line.strip())
    except FileNotFoundError:
        print(f"文件 {filename} 不存在")
    return lines
```

### 游戏循环

```python
def game_loop():
    running = True
    while running:
        # 处理输入
        player_input = get_player_input()
        
        # 更新游戏状态
        update_game_state(player_input)
        
        # 渲染游戏画面
        render_game()
        
        # 检查退出条件
        if player_input == "quit":
            running = False
    
    print("游戏结束")
```

## 循环控制语句对比

| 语句 | 作用 | 使用场景 |
|------|------|----------|
| break | 立即退出循环 | 找到目标、用户取消、错误处理 |
| continue | 跳过本次循环剩余代码 | 过滤无效数据、跳过特定情况 |
| pass | 占位，不做任何事 | 空循环体、条件判断 |

## 学习要点

- ✅ while 循环适合条件驱动的循环
- ✅ for 循环适合序列遍历
- ✅ 使用 break 时要小心避免死循环
- ✅ while-else 在条件为假时执行 else 块
- ✅ 在循环中修改循环变量可能导致意外行为

## 注意事项

- ⚠️ 确保 while 循环的条件最终会变为 False
- ⚠️ 使用无限循环时要提供明确的退出条件
- ⚠️ 注意循环变量的更新，避免死循环
- ⚠️ 理解 for-else 和 while-else 的语义

## 下一步计划

接下来我们将学习函数定义与调用基础，包括：
- 函数定义语法
- 函数调用方式
- 函数的返回值
- 函数复用优势
