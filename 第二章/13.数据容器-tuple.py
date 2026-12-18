# 元组:
#   一旦定义完成 不可修改
#  定义元组:
#          元组名称 = (元素1,元素2,...)
# 定义空元组:
#             元组名称 = ()
#             元组名称 = tuple()
from turtledemo.penrose import sun

t1 = (80,95,78,50,76,80,85,20)
print(t1)
print(type(t1))

# 索引访问
print(t1[0])
print(t1[-1])

# 切片
print(t1[0:5:1])

# count() 出现的次数
print(t1.count(80))

#index() 第一次出现的索引
print(t1.index(80))

print('--------------------------')

# 注意点: 如果定义单元素的元组 单个元素之后需要加上逗号, 比如(100,)
# t2 = ()
# print(t2)
# print(type(t2))
#
# t3 = (100,)
# print(t3)
# print(type(t3))

# 元组 --组包与解包
#       组包: 将多个值合并到一个容器(元组、列表)
#       解包: 将容器(元组、列表)解开成独立的元素 分别赋值给多个变量

# t1 = (5,7,9,11)
# t2 = 5,7,9,1
#
# print(type(t1))

point = (3,5)
x,y = point
print(x)
print(y)

nums = (10, 20, 30, 40, 50)

first, *middle, last = nums
print(first)   # 10
print(middle)  # [20, 30, 40]  <-- 注意这里接住的是 list
print(last)    # 50
print('-------------------------------------------')
# 案例
#   根据提供的学生成绩单 完成如下需求
#     1.计算每个学生的总分 各科平均分 然后一并输出出来
#     2.统计各科成绩的最低分 最高分 平均分 并输出
#     3.查找成绩优秀(平均分大于90)的学生 并输出

scores =(
    ("S001", "王林", 85, 92, 78),
    ("S002", "李慕婉", 92, 88, 95),
    ("S003", "十三", 78, 85, 82),
    ("S004", "曾牛", 88, 79, 91),
    ("S005", "周轶", 95, 96, 89),
    ("S006", "王卓", 76, 82, 77),
    ("S007", "红蝶", 89, 91, 94),
    ("S008", "徐立国", 75, 69, 82),
    ("S009", "许木", 86, 89, 98),
    ("S010", "遁天", 66, 59, 72),
)
print("学号 \t\t 姓名 \t\t 语文 \t\t 数学 \t\t 英语 \t\t 总分 \t\t 平均分")
for s in scores:
    total = s[2] + s[3] + s[4]
    avg = total / 3
    print(f"{s[0]} \t\t {s[1]} \t\t {s[2]} \t\t {s[3]} \t\t {s[4]} \t\t {total} \t\t {avg:.1f}")


chinese_scores = [s[2] for s in scores]
min_chines = min(chinese_scores)
max_chinese =max(chinese_scores)
average_chinese =sum(chinese_scores)/ len(chinese_scores)
print(f"语文最低分:{min_chines} \t 语文最高分:{max_chinese} \t 语文平均分:{average_chinese}")

chinese_math = [s[3] for s in scores]
min_math = min(chinese_math)
max_math = max(chinese_math)
average_math = sum(chinese_math) / len(chinese_math)
print(f"数学最低分:{min_math} \t 数学最高分:{max_math} \t 数学平均分:{average_math}")

chinese_English = [s[4] for s in scores]
min_English = min(chinese_English)
max_English = max(chinese_English)
average_English = sum(chinese_English) / len(chinese_English)
print(f"英语最低分:{min_English} \t 英语最高分:{max_English} \t 英语平均分:{average_English}")

print("优秀学生(平均分大于>90)名单如下:")
for s in scores:
    total = s[2] + s[3] + s[4]
    avg = total / 3
    if avg > 90:
        print(f"学号:{s[0]} \t 姓名:{s[1]} \t 平均分:{avg:.1f}",)