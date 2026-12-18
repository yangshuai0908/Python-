# for 循环遍历字符串

# msg = "hello-world"
# for i in msg: # i 表示遍历出来的元素; msg 表示需要遍历的数据
#     print(i)
# else:
#     print("循环结束")

# 案例
#   1.计算 1-100之间所有奇数之和
#   2.计算100-500之间所有3的倍数的数字之和
#  range(end) 获取会从 0 开始 到 end 结束的数字序列(不含 end 本身)  range(5) 0,1,2,3,4
#  range(start,end) 获取一个从 start 开始到end 结束的数字序列(不含 end 本身)  range(2,8) 2,3,4,5,6,7
#  range(start,end,step)  获取一个从 start 开始到end 结束的数字序列,step步长(不含 end 本身) range(0,10,2) 0,2,4,6,8
# total = 0
# for i in range(1,101):
#     if i % 2 != 0:  # 奇数
#         total += i
#     print(total)

# for i in range(100,501):
#     if i % 3 == 0:
#         total += i
#     print(total)

# 嵌套循环:根据输入的长方形的长度 m, 宽度n, 打印一个长方形
#     print("*") 自带换行效果,每一次执行都会输出新的一行
#       print("*",end="") end 表示的是每一次输出什么结束;默认\n 表示换行
# c = int(input("请输入长方形的长度: "))
# k = int(input("请输入长方形的宽度: "))
#
# for i in range(k): # 控制行
#     for y in range(c): # 控制列
#          print("*", end="  ")
#     print("*")

# 嵌套循环案例: 打印99乘法表
# for i in range(1,10): # 外层循环 - 控制行
#     for j in range(1,i+1): #内层循环 - 控制列
#         print(f"{j} x {i} = {i*j}",end="\t")
#     print()

# 案例
# 根据输入的直角边的边长 打印等腰直角三角形

# side = int(input("请输入直角边的边长:"))
# for i in range(1,side+1):
#     for j in range(1,i+1):
#         print("*",end="\t")
#     print()

# 根据输入的数字,打印对应的数字金字塔
# number = int(input("请输入数字:"))
# for i in range(1, number + 1):
#     for j in range(1, i + 1):
#         print(j,end="\t")
#     print()


for i in range(8):
    row = ""
    for j in range(8):
        if (i + j) % 2 == 0:
            row += "■"
        else :
            row += "□"
    print(row)

