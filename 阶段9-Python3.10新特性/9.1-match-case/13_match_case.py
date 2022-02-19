# 13_match_case.py - match-case 语句示例

# match-case 基础
status = "active"

match status:
    case "active":
        action = "allow"
    case "pending":
        action = "wait"
    case _:
        action = "reject"

# 状态机
match state:
    case "idle":
        # 处理空闲状态
    case "running":
        # 处理运行状态
    case "error":
        # 处理错误状态

print("match-case 语句示例完成")
