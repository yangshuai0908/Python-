# if条件判断 如果分数超过680 我就去清华读书
Fraction = 580
if Fraction >= 680:
    print("我就是清华的人!")
print("______________________")
# 案例:

# ok_account = 18888888888
# ok_password = 666777
#
# account = int(input("请输入账号哦"))
# password = int(input("请输入密码哦"))
#
# if account == ok_account and password == ok_password:
#     print("登录成功!")
# if account != ok_account or password != ok_password:
#     print("账号或密码错误")

# if 语句的进阶
# ok_account = 18888888888
# ok_password = 666777
#
# account = int(input("请输入账号哦"))
# password = int(input("请输入密码哦"))
#
# if account == ok_account and password == ok_password:
#     print("登录成功!")
# else :
#     print("账号或密码错误")
print("________________________")

# 案例:
# year = int(input("请输入年份,我来判断是平年还是闰年?"))
# if (year % 4 == 0 and year % 100 != 0) or year % 400 == 0:
#     print(f"{year} 是闰年")
# else :
#     print(f"{year} 是平年")

# 案例:
# 1. 根据用户输入的数字,判断该数字是奇数还是偶数
# number = int(input("请输入一个数字?"))
# if number % 2 == 0:
#     print(f"{number} 是偶数")
# else:
#     print(f"{number} 是奇数")
# 2.根据用户输入的年龄,判断该用户是否已经成年(>= 18 成年; 否则 未成年)
# age = int(input("请输入你的年龄?"))
# if age >= 18:
#     print(f"你已经{age}岁,成年了")
# else:
#     print(f"你才{age}岁,还没有有成年")
# # 3.根据用户输入的数字,判断该数字是正数还是负数
# just = float(input("请输入一个数字?"))
# if just > 0:
#     print(f"{just}为正数")
# else:
#     print(f"{just}为负数")
# 4.根据用户输入的考试分数,判断该分数是否合格了(大于等于60就是及格)
# Fraction = 60
# User_fraction = float(input("请输入你的考试分数"))
# if User_fraction >= 60:
#     print(f"你的成绩为{User_fraction},合格")
# else :
#     print(f"你的成绩为{User_fraction},下次加油")
print("________________________")

# if ... elif .... else 实例: 根据用户输入的数字,判断该数字是正数还是负数 还是0
# num = int(input("请输入数字:"))
# if num > 0:
#     print("为正数")
# elif num < 0:
#     print("为负数")
# else :
#     print("为0")
# 案例 根据用户名 密码 进行登录 用户名密码为 admin 666888 或root 123456 或 zhansgan 111111 则输出登录成功 否者提示用户名或密码错误
# user = str(input("请输入账号?"))
# mima = int(input("请输入密码?"))
# user1 = "admin"
# user2 = "root"
# user3 = "zhansgan"
# mima1 = 666888
# mima2 = 123456
# mima3 = 111111
#
#
# if user == user1 and mima == mima1 or user == user2 and mima == mima2  or user == user3 and mima == mima3:
#     print("登录成功")
# else :
#     print("用户名或密码错误")

"""
 案例 三角形类型判断: 根据输入的三个边的边长(正整数) 判定是等边三角形 等腰三角形 普通三角形 还是不能构成三角形
 1.三角形形成的条件 两边之和大于第三边
 判定规则:
     三边相等:等边三角形   两边相等:等腰三角形   三边都不相等:普通三角形
"""
# side1 = int(input("请输入第一个边的边长"))
# side2 = int(input("请输入第二个边的边长"))
# side3 = int(input("请输入第三个边的边长"))
# if (
#         side1 <=0
#         or side2 <=0
#         or side3 <=0
#         or side1 + side2 <=side3
#         or side1 + side3 <=side2
#         or side2 + side3 <=side1
# ):
#     print("不能构成三角形")
# elif side1 == side2 == side3:
#     print("等边三角形")
# elif side1 == side2 or side1 == side3 or side2 == side3:
#     print("等腰三角形")
# else :
#     print("普通三角形")

"""
    案例 : 北京市居民年度用电电费计算 根据输入的用电度数 计算电费
    阶梯电价规则
        1. 2880以下    单价 0.4883元/度
        2. 2880-4800  单价 0.5383元/度
        3. 4800度以上  单价 0.7883元/度
"""
degree = int(input("请输入度数?"))
if degree <= 2880:
    print("你家的电费为:", degree * 0.4883)
elif degree <= 4800:
    print("你家的电费为:",2880 * 0.4883 + (degree - 2880) * 0.5383)
else :
    print("你家的电费为:",2880 * 0.4883 + (4800 - 2880) * 0.5383 + (degree - 4800) * 0.7883)

