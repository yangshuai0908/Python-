"""
采用面向对象的编程思想，开发一个购物车管理系统，实现商品信息的添加、修改、删除、查询功能。
系统使用自定义对象存储商品数据，通过控制台菜单与用户交互。具体功能如下：

1. 添加购物车：用户根据提示录入商品名称、以及该商品的价格、数量，保存该商品信息到购物车。
2. 修改购物车：要求用户输入要修改的购物车商品名称，然后再提示输入该商品的价格、数量，输入完成后修改该商品信息。
3. 删除购物车：要求用户输入要删除的购物车名称，根据名称删除购物车中的商品。
4. 查询购物车：将购物车中的商品信息展示出来，格式为："商品名称：xxx，商品价格：xxx，商品数量：xxx"。
5. 退出购物车
"""
from random import choice


# 商品类
class Goods:
    def __init__(self, goods_name, goods_price, goods_num):
        self.goods_name = goods_name
        self.goods_price = goods_price
        self.goods_num = goods_num

    def __str__(self):
        return (
            f"商品名称:{self.goods_name} | 商品价格:{self.goods_price} | 商品:{self.goods_num}")

    # 修改购物车
    def update_car(self, goods_name=None, goods_price=None, goods_num=None):
        if goods_name is not None:
            self.goods_name = goods_name
        if goods_price is not None:
            self.goods_price = goods_price
        if goods_num is not None:
            self.goods_num = goods_num


# 购物车管理系统
class ShoppingCart:
    def __init__(self):
        self.ShoppingCart_list = []

    # 添加商品
    def add_shopping_car(self):
        GoodsName = input("请输入商品名称:")
        # 判断商品是否存在 如果存在就存储 否则添加失败
        for s in self.ShoppingCart_list:
            if s.name == GoodsName:
                print("该商品已存在")
                return
        GoodsPrice = float(input("请输入商品价格:"))
        GoodsSum = float(input("请输入商品数量:"))
        stu = Goods(GoodsName, GoodsPrice, GoodsSum)
        self.ShoppingCart_list.append(stu)
        print("商品添加成功!")

    # 修改购物车
    def update_shopping_car(self):
        goodsname = input("请输入要修改的商品名称:")
        # 根据商品名称找到该商品
        for s in self.ShoppingCart_list:
            if s.goods_name == goodsname:
                print(f"当前商品的信息:{s}")
                GoodsPrice = float(input("请输入要修改的商品价格:"))
                GoodsSum = float(input("请输入要修改的商品数量:"))
                s.update_car(goods_price=GoodsPrice, goods_num=GoodsSum)
                return
        print("未找到该商品!")

    # 删除购物车
    def del_shopping_car(self):
        goodsname = input("请输入商品名称:")
        for s in self.ShoppingCart_list:
            if s.goods_name == goodsname:
                self.ShoppingCart_list.remove(s)
                print("该商品已删除!")
                return
        print("未找到该商品")

    # 查询购物车
    def list_shopping_car(self):
        for s in self.ShoppingCart_list:
            print(s)

    # 运行系统
    def run(salf):
        print(f"欢迎使用购物车管理系统!")
        while True:
            print()
            print("##################################################################")
            print(
                "#1.添加购物车  2.修改购物车 3.删除购物车 4.查询购物车 5.退出购物车 #",
            )
            print("##################################################################")

            choice = input("请选择要执行的操作,输入1-5:")
            match choice:
                case "1":
                    salf.add_shopping_car()
                case "2":
                    salf.update_shopping_car()
                case "3":
                    salf.del_shopping_car()
                case "4":
                    salf.list_shopping_car()
                case "5":
                    print("再见")
                    break
                case _:
                    print("输入有误")


if __name__ == "__main__":
    shopping_cart = ShoppingCart()
    shopping_cart.run()
