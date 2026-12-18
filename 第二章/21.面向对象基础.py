# # 定义类
# class Car:
#     pass
#
#
# # 创建对象
# c1 = Car()
# # 动态为对象添加属性
# c1.color = "red"
# c1.brand = "宝马"
# c1.price = 500000
#
# print(c1.color)
# print(c1.brand)
# print(c1.price)
# print(c1.__dict__)


# 定义类
# class Car:
#     def __init__(self, name, brand, price, color):
#         self.name = name
#         self.brand = brand
#         self.price = price
#         self.color = color
#
#
# # 创建对象
# c1 = Car("宝马", "x5", 500000, "黄色")
# print(c1.__dict__)


# ------------------------定义类--实例方法-----------------------------------------
# class Car:
#     def __init__(self, name, brand, price, color):
#         self.name = name
#         self.brand = brand
#         self.price = price
#         self.color = color
#
#     def running(self):
#         print(f"{self.brand} {self.name} 正在高速行驶...")
#
#     def total_cost(self, discount, rate):
#         """
#         计算提车的总费用 包含两个部分 车的价格 税费
#         :param discount: 折扣
#         :param rate:  税率
#         :return: 提车的费用
#         """
#         return self.price * discount + self.price * rate
#
#
# # 创建对象
# c1 = Car("宝马", "x5", 500000, "黄色")
#
# total_cost = c1.total_cost(0.9, 0.1)
#
# c1.running()
# print(f"提车总价为: {total_cost:.0f}")

# -------------------------------定义类-魔法方法------------------------------------------
# class Car:
#     def __init__(self, name, brand, price, color):
#         self.name = name
#         self.brand = brand
#         self.price = price
#         self.color = color
#
#     def running(self):
#         print(f"{self.brand} {self.name} 正在高速行驶...")
#
#     def total_cost(self, discount, rate):
#         return self.price * discount + self.price * rate
#
#     #     魔法方法
#     def __str__(self):
#         return f"{self.name}, {self.brand}, {self.price}, {self.color}"
#     def __eq__(self, other):
#         return self.name == other.name and self.brand == other.brand
#     def __lt__(self, other):
#         return self.price < other.price
# # 创建对象
# c1 = Car("宝马", "x5", 500000, "黄色")
# c2 = Car("xiaomi", "su", 600000, "黄色")
#
# print(c1)
# print(c2)
#
# print(c1 == c2)
# print(c1 < c2)

# -------------------------------实例属性 与 类属性-----------------------------------
class Car:
    # 类属性 (所有实例对象共享)
    whell = 4  #轮胎数量
    tax_rate = 0.1 # 购置税
    def __init__(self, name, brand, price, color):
        self.name = name
        self.brand = brand
        self.price = price
        self.color = color
        self.whell = 1

    def running(self):
        print(f"{self.name}, {self.brand}, {self.price}, {self.color}")
    def total_cost(self, discount, rate=0.1):
        return self.price * discount + self.price * rate

c1 = Car("BYD","汉",180000,"白色")
c2 = Car("Tesla","Mode Y",260000,"黑色")
print(c1.whell)  #通过实例对象 查找属性时 会先查找实例属性 实例属性不存在 再查找类属性

# 通过类名访问类属性
print(Car.whell)





















