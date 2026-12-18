# 字面量写法
from site import addpackage

print("100")   #整数(int)
print("3.14")  #浮点小数(float)
print("True")  #布尔(bool)
print("False") #布尔(bool)
print("hello world") #字符串(str)
print("____________________") # 字符串(str)
print(None) # 空值(NoneType)

# 布尔类型本质也是整数类型 (True - 1 ;False - 0)
print(True + 1) #2
print(False - 1) #-1

print("____________________")

# 变量: 程序中用来存储单个数据的容器,通常会把经常变化的数据存储在变量中
# python 是动态类型语言, 一个变量是可以存储不同类型的数据的(项目开发中,通常只存储一种类型的语言)

num = 1114.1
print(num)

num = num + 1
print(num)

num = "ok"
print(num)

num = True
print(num)


# 案例
play1 = 20.7 # 基础播放量
addPlay = 50 # 每一个月增加的播放

print("第一个月播放量:",play1 + addPlay)
print("第二个月播放量:",play1 + addPlay + addPlay)

# 案例(升级版)
play2,addPlay1 = 20.7,50

print("第一个月播放量:", play2 + addPlay1)
print("第二个月播放量:", play2 + addPlay1 + addPlay1)

print("____________________")
# 标识符
# True = 1
# print(True)

name1 = "python"
print(name1)

# 案例
# a = 10
# b = 20
# c = a
# a = b
# b = c

# print(a , b)

# 要求是: c=100 a=200 b= 300
a = 100
b = 200
c = 300

d = c # d=300

c = a # c=100
a = b # a=200
b = d # b=300

print("c:",c,"a:",a,"b:",b,)
