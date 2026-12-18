# 常见数据类型------>type() 获取指定的字面量或变量的类型
print(type(10))    # int
print(type(3.14))  # float
print(type(True))  # bool
print(type(False)) # bool
print(type(None))  # NoneType

num = 10
print(type(num))

# 常见数据类型----> isinstance(数据,类型)-->bool值 --->判定数据是否是指定的类型,如果是 True 否则 False

print(isinstance(num,int))   # True
print(isinstance(num,float)) # False
print(isinstance(num,bool))  # False

print("______________________")
# 字符串
# 三种定义方式(双引号 单引号  三引号(多行字符串)))
s1 = "hello"
s2 = 'world'
s3 ="""
    到了怕是了肯定
     都没空啊啥的
 """

print(s1)
print(s2)
print(s3)

print(type(s1))
print(type(s2))
print(type(s3))


print("______________________")

# 定义字符串--->It's very good
# 转义字符 \' \" \n \t
msg = 'It\'s very good'
print(msg)

msg2 ="It's very good"
print(msg2)

msg3 = "hello 的意思是 \"你好\""
print(msg3)
msg4 = 'hello 的意思是 \"你好\"'
print(msg4)

print('几点回来?\n晚上8点回去')
# \n 换行  \t 缩进 tab
print('\t你晚上几点回来?\n\t我晚上8点回去')

print('---------------------')
# 字符串拼接
s1 = "人生苦短" "我用python" "ok"
print(s1)

s2 = "人生苦短"
s3 = "我用python"
print('龟叔说:' + s2 + "," + s3)

# 案例: ------>str(int 数字) ---->将int 类型的数字转为字符串
name = "杨帅"
age = 18
pro = "软件工程"
hobby = "python、Java"
message = "大家好,我是" + name + "," + str(age) + "岁,学习的专业" + pro + "," + hobby

print(message)

print('---------------------')

# 字符串格式化
# 其中% 表示我要占位,s表示将变量转为字符串放入占位的位置
a1 = "杨帅"
print("大家好,我是%s,欢迎大家进入python课程学习" % a1)

a2 = "人生苦短"
a3 = "我用python"
print("吉多.范罗苏姆:%s,%s" % (a2,a3))
print('----------------------------')
# 也可以通过 f"内容{变量/表达式}"的形式来完成快速格式化
name1 = "python"
print(f"大家好,我是{name1},欢迎大家进入python课程学习")
a4 = "人生苦短"
a5 = "我用python"

print(f"吉多.范罗苏姆:{a4},{a5}")