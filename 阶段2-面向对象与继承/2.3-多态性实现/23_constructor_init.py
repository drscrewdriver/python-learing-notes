#!/usr/bin/env python3
"""
构造函数__init__示例
"""

class User:
    """用户类示例"""
    
    def __init__(self, username, email, age=None):
        """初始化用户对象"""
        self.username = username
        self.email = email
        self.age = age
        self.created_at = self._get_current_time()
        self.is_active = True
        self.login_count = 0
    
    def _get_current_time(self):
        """获取当前时间"""
        from datetime import datetime
        return datetime.now()
    
    def login(self):
        """用户登录"""
        self.login_count += 1
        return f"用户 {self.username} 登录成功"
    
    def get_user_info(self):
        """获取用户信息"""
        age_info = f"，年龄：{self.age}" if self.age else ""
        return f"用户名：{self.username}，邮箱：{self.email}{age_info}"

class ShoppingCart:
    """购物车类示例"""
    
    def __init__(self, user_id, max_items=100):
        """初始化购物车"""
        self.user_id = user_id
        self.items = []  # 商品列表
        self.max_items = max_items
        self.total_price = 0.0
        self.created_at = self._get_current_time()
    
    def _get_current_time(self):
        """获取当前时间"""
        from datetime import datetime
        return datetime.now()
    
    def add_item(self, item_name, price, quantity=1):
        """添加商品"""
        if len(self.items) >= self.max_items:
            return "购物车已满，无法添加更多商品"
        
        item = {
            'name': item_name,
            'price': price,
            'quantity': quantity,
            'subtotal': price * quantity
        }
        self.items.append(item)
        self.total_price += item['subtotal']
        return f"已添加 {item_name} 到购物车"
    
    def get_cart_summary(self):
        """获取购物车摘要"""
        item_count = sum(item['quantity'] for item in self.items)
        return f"购物车中有 {item_count} 件商品，总价：${self.total_price:.2f}"

def main():
    """主函数"""
    # 创建用户对象
    user1 = User("alice123", "alice@example.com", 25)
    print(user1.get_user_info())
    print(user1.login())
    
    # 创建购物车对象
    cart = ShoppingCart(user1.username, max_items=50)
    cart.add_item("Python书籍", 29.99, 2)
    cart.add_item("笔记本电脑", 999.99)
    print(cart.get_cart_summary())

if __name__ == "__main__":
    main()