"""
    案例: 根据输入的用户名和密码执行登录操作,具体要求如下:
        1. 正确的用户名和密码为admin/666888 zhangsan/123456 root/888666
        2. 输入用户名和密码进行登录,直到登录成功 程序结束运行 如果登录失败 则继续输入用户名和密码进行登录
        3. 输入的用户名和密码不能为空
        4. 登录成功 输出 登录成功
        5. 登录失败 输出 登录失败
        break: 只能后出现在循环中 表示结束,跳出循环的含义(break 跳出循环时 while 后面的else 中的代码将不会执行)
        continue: 只能后出现在循环中 表示中断本次循环 直接进入下一次循环
"""
# while True:
#     username = input("请输入用户名:")
#     password = input("请输入密码:")
#     if username == "" or password == "":
#         print("用户名和密码不能为空")
#         continue
#     if username == "admin" and password == "666888":
#         print("登录成功")
#         break
#     elif username == "zhangsan" and password == "123456":
#         print("登录成功")
#         break
#     elif username == "root" and password == "888666":
#         print("登录成功")
#         break
#     else :
#         print("登录失败")

"""
    案例: 随机生成一个数字,然后猜出对应的数字
"""

# import random
# random_number = random.randint(1, 100)
#
#
# while random_number:
#     num = int(input("请输入一个数字:"))
#     if num > random_number:
#         print("你输入的数字太大了")
#     elif num < random_number:
#         print("你输入的字太小了")
#     else:
#         print("恭喜你,猜对了")
#         break
# print(random_number)


"""
案例: 将1-1000之间(含1000) 所有的5的倍数的数字累加起来
"""
# total = 0
# for i in range(1, 1001):
#     if i % 5 == 0:
#         total += i
#     print(total)


"""
案例: 统计字符串 "akiwksjakdiklowiqaamnvbamvaxnsjkaaxkjd" 字符串有多少个a和k
"""
length = "akiwksjakdiklowiqaamnvbamvaxnsjkaaxkjd"
numa = 0
numb = 0
for i in length:
    if i == "a" :
        numa += 1
    elif i == "k" :
        numb += 1

print("a 的个数:", numa)  # 8
print("k 的个数:", numb)  # 6
print("a 和 k 总数:", numa + numb)

