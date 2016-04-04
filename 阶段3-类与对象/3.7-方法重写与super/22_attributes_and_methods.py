#!/usr/bin/env python3
"""
属性与方法基础示例
"""

class BankAccount:
    """银行账户类示例"""
    
    # 类属性
    bank_name = "Python Bank"
    total_accounts = 0
    
    def __init__(self, account_holder, initial_balance=0):
        """初始化银行账户"""
        self.account_holder = account_holder  # 实例属性
        self.balance = initial_balance         # 实例属性
        self._account_number = self._generate_account_number()  # 受保护属性
        BankAccount.total_accounts += 1
    
    def deposit(self, amount):
        """存款方法（实例方法）"""
        if amount > 0:
            self.balance += amount
            return f"存入 {amount} 元成功"
        return "存款金额必须大于0"
    
    def withdraw(self, amount):
        """取款方法（实例方法）"""
        if 0 < amount <= self.balance:
            self.balance -= amount
            return f"取出 {amount} 元成功"
        return "取款失败：余额不足或金额无效"
    
    @classmethod
    def get_total_accounts(cls):
        """获取总账户数（类方法）"""
        return cls.total_accounts
    
    @staticmethod
    def _generate_account_number():
        """生成账户号码（静态方法）"""
        import random
        return f"ACC{random.randint(10000, 99999)}"
    
    def get_account_info(self):
        """获取账户信息"""
        return f"账户持有人：{self.account_holder}，余额：{self.balance}元"

def main():
    """主函数"""
    # 创建账户对象
    account1 = BankAccount("张三", 1000)
    account2 = BankAccount("李四", 500)
    
    # 使用实例方法
    print(account1.deposit(200))
    print(account1.withdraw(150))
    print(account1.get_account_info())
    
    # 使用类方法
    print(f"银行总账户数：{BankAccount.get_total_accounts()}")
    
    # 访问类属性
    print(f"银行名称：{BankAccount.bank_name}")

if __name__ == "__main__":
    main()