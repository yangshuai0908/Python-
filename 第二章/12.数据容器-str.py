# 字符串-基本操作  ----->不可变的(无法修改) 有序性 可迭代性
# s = "Hello-python"
# print(s[4])
# print(s[-8])
#
# for i in s:
#     print(i)
# print("----------------")
#
# # 切片
# print(s[0:5:1])
# print(s[:5:])
# print(s[:5])
#
# print(s[6:12:1])
# print(s[6::1])
#
# # 步长
# print(s[0:5:2])
# print(s[-1:-7:-1])
from operator import index

# 字符串的常用方法
#      find()   在字符串中查找子串 返回第一次出现的索引位置 找不多返回-1             s.find("python")
#     count()           统计子串在字符串中出现的次数                            s.count("H")
#     upper()           将字符串中的所有字母转换为大写                           S.upper()
#     lower()           将字符串中的所有字母转换为小写                           s.lower()
#     split()           将字符串按指定分隔符分割成列表                           s.split(' ')
#     strip()           去除字符串两端的空白字符或指定字符                        s.strip()/s.strip('*')
#   replace()           将字符串中的指定子串替换为新的子串                        s.replace('H','C')
# startswith()          检查字符串是否以指定子串开头.返回布尔值(区分大小写)                    s.startswith('P')

s = "Hello-Python-Hello-World"

# find()
index = s.find("-")
print(index)

# count()
index2 = s.count("-")
print(index2)

# upper()
index3 = s.upper()
print(index3)

# lower()
index4 = s.lower()
print(index4)

# split()
index5 = s.split("-")
print(index5)

# strip()
index6 = s.strip("*")
print(index6)

# replace()
index7 = s.replace("-","_")
print(index7)

# startswith()
index8 = s.startswith("H")
print(index8)

# 案例
# 邮箱格式验证:用户输入一个邮箱 验证邮箱格式是否正确(包含有个@和至少一个.),如果输入正确,输出邮箱格式正确 否则输出邮箱格式错误

# email = str(input("请输入邮箱:"))
# if email.count("@") == 1 and email.count(".") >= 1 :
#     print("邮箱格式正确")
# else:
#     print("邮箱格式错误")

# 方式二 in 运算符 --->判断子串是否存在字符串中 存在 返回True 否则 返回False
# email = str(input("请输入邮箱:"))
# if email.count("@") == 1 and '.' in email:
#     print("邮箱格式正确")
# else:
#     print("邮箱格式错误")

# 案例
#   输入一个字符串 判断该字符串是否会回文(两边对称)
title = input("请输入一个字符串")
if title == title[::-1]:
    print("是回文")
else:
    print("不是回文")
print(title)



# 将用户输入的10个字符串,反转后全部转为大写 然后记录在列表中 最后将列表内容 遍历输出出来
# lite = []
# for i in range (1,11):
#     user_input = input("请输入")
#     new_user_input = user_input[::-1].upper()
#     lite.append(new_user_input)
# print(lite)
# for i in lite:
#     print(i)

