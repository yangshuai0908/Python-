# 获取键盘上输入的数据----->input()
name = input("请输入你的名字?")
print(f"欢迎你,{name}")

age = input("请输入你的年龄?")
print(f"您今年{age}岁")
print("________________________")

# 案例
# 小智有10000  1 输入密码 2 输入取出金额 3 计算余额
money = 10000

password = input("请输入密码?")
print(f"密码为{password}")

Amount = input("请输入取的金额?")
print(f"你输入的金额为{Amount}")

print("余额为:",money - int(Amount) )