# 函数的参数类型
# 加
def add(x, y):
    return x + y


# 减
def subtract(x, y):
    return x - y


# 乘
def multiply(x, y):
    return x * y


# 除
def divide(x, y):
    return x / y


def calc(x, y, oper):
    return oper(x, y)


print(calc(1, 2, oper=add))
print(calc(1, 2, oper=subtract))
print(calc(1, 2, oper=multiply))
print(calc(1, 2, oper=divide))

# 匿名函数
# 定义匿名函数
# lambda 参数列表:函数体
# lambda :print("--------------")
out_line = lambda: print('----------------')
out_line()

res = lambda x, y: x + y
print(res(1, 2))

data_list = ["c++", "c", "python", "jack", "php", "java", "go", "rust", "javascrtpt"]
data_list.sort(key=lambda x: len(x))  # 匿名函数典型应用场景
print(data_list)


# 计算n的阶乘
# 递归调用: 指的是在函数中自己调用自己的情况
def factorial(n):
    if n == 0:
        return 1
    return n * factorial(n - 1)


print(factorial(10))

# 电商订单计算器
"""
定义一个用于根据传入的一批商品信息（商品名、价格、数量）、优惠（优惠券、积分抵扣）、运费信息计算订单的总金额的函数。
具体规则如下：
    1. 优惠券需要商品金额满5000才可以使用，且优惠券金额不能超过商品总价。
    2. 积分抵扣需要商品总金额满5000才可以使用，100积分抵扣1元（且抵扣金额不能超过商品总价，积分只能整百抵扣）。
"""


def calc_order_cost(*args, coupon, score, express):
    """
        根据传入的一批商品信息(商品名 价格 数量) 优惠(优惠券 积分抵扣) 运费信息计算订单的总金额
    :param args:  商品信息(商品名 价格 数量)---->("鼠标",188,2)("键盘",200,4)
    :param coupon:  优惠券
    :param score: 积分
    :param express: 运费
    :return: 订单的总金额
    """
    # 订单的总金额 = 商品价格 * 数量 - 优惠券 - 积分抵扣 + 邮费
    #     1.计算商品的总金额
    price_list = [goods[1] * goods[2] for goods in args]
    price_cost = sum(price_list)
    #     2. 扣减优惠券
    if price_cost >= 5000 and coupon <= price_cost:
        price_cost -= coupon
    #     3.扣减积分抵扣
    if price_cost >= 5000 and score // 100 <= price_cost:
        price_cost -= score // 100
    #     4. 添加运费
    price_cost += express

    return price_cost


res = calc_order_cost(("鼠标", 188, 2), ("键盘", 388, 1), ("手机", 6999, 1), coupon=10, score=4000, express=9.9)
print(res)


