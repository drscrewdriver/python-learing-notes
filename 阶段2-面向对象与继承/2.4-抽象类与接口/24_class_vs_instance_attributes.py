#!/usr/bin/env python3
"""
类属性与实例属性示例
"""

class Company:
    """公司类示例"""
    
    # 类属性
    company_name = "Python科技有限公司"
    total_employees = 0
    company_email_domain = "python-company.com"
    
    def __init__(self, employee_name, department, salary):
        """初始化员工"""
        # 实例属性
        self.employee_name = employee_name
        self.department = department
        self.salary = salary
        self._employee_id = self._generate_employee_id()  # 受保护属性
        self.__performance_rating = 0  # 私有属性
        
        # 更新类属性
        Company.total_employees += 1
    
    def _generate_employee_id(self):
        """生成员工ID"""
        import random
        return f"EMP{random.randint(1000, 9999)}"
    
    def get_employee_email(self):
        """获取员工邮箱"""
        # 使用类属性
        username = self.employee_name.lower().replace(" ", ".")
        return f"{username}@{Company.company_email_domain}"
    
    def update_performance(self, rating):
        """更新绩效评级"""
        if 1 <= rating <= 5:
            self.__performance_rating = rating
        else:
            print("绩效评级必须在1-5之间")
    
    def get_performance(self):
        """获取绩效评级"""
        return self.__performance_rating
    
    @classmethod
    def get_company_info(cls):
        """获取公司信息"""
        return f"公司：{cls.company_name}，员工总数：{cls.total_employees}"
    
    @staticmethod
    def get_business_hours():
        """获取工作时间"""
        return "周一至周五 9:00-18:00"

def demonstrate_attributes():
    """演示属性的使用"""
    
    # 访问类属性
    print("=== 类属性访问 ===")
    print(f"公司名称：{Company.company_name}")
    print(f"员工总数：{Company.total_employees}")
    
    # 创建员工对象
    emp1 = Company("张三", "技术部", 15000)
    emp2 = Company("李四", "市场部", 12000)
    
    print("\n=== 实例属性访问 ===")
    print(f"员工1：{emp1.employee_name}，部门：{emp1.department}")
    print(f"员工2：{emp2.employee_name}，部门：{emp2.department}")
    
    # 通过实例访问类属性
    print(f"员工1所在公司：{emp1.company_name}")
    print(f"员工2所在公司：{emp2.company_name}")
    
    # 使用类方法
    print(f"\n=== 类方法使用 ===")
    print(Company.get_company_info())
    
    # 使用实例方法
    print(f"\n=== 实例方法使用 ===")
    print(f"员工1邮箱：{emp1.get_employee_email()}")
    print(f"员工2邮箱：{emp2.get_employee_email()}")
    
    # 访问私有属性
    emp1.update_performance(4)
    print(f"员工1绩效：{emp1.get_performance()}")
    
    # 属性遮蔽演示
    print(f"\n=== 属性遮蔽演示 ===")
    print(f"修改前，员工1的公司：{emp1.company_name}")
    
    # 修改实例的类属性（实际上创建实例属性）
    emp1.company_name = "临时公司"
    print(f"修改后，员工1的公司：{emp1.company_name}")
    print(f"类属性不变：{Company.company_name}")
    print(f"员工2的公司：{emp2.company_name}")
    
    # 动态添加实例属性
    emp1.temp_project = "新项目"
    print(f"\n动态添加属性：{emp1.temp_project}")
    # print(emp2.temp_project)  # 会报错，因为emp2没有这个属性

if __name__ == "__main__":
    demonstrate_attributes()