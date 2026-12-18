"""
    列表:
        定义:列表名称 = [元素1,元素2,元素3...] s = [1,2,12,15,487]
        特点:
            1. 可以存储不同类型的元素
            2. 元素有序 可以重复 元素可以修改
"""
from builtins import max

s = [1, 2, 12, 15, 487, "hello", True]
# 获取类型
print(type(s))
# 获取元素
print(s[0])  # 正向索引  从0(下标)  从前往后
print(s[-1])  # 反向索引 从-1(下标) 最后往前
# 修改数据类型
s[-2] = "hello world"
print(s)
# 如果指定的索引超出范围将会报错 list assignment index out of range
# s[10] = "hello world"
# print(s)

# 删除
del s[-1]
print(s)

"""
    列表-切片
        序列数据[开始索引:结果索引:步长]
        不包含结束索引位置对应的元素(开始索引指定默认为0 结束索引未指定默认为列表的长度(直到列表的末尾);步长未指定默认为1)
        索引采用正向 反向索引都可以
        步长是选取间隔 默认步长1
"""
a = [1, 2, 3, 4, 5, 6, 7, 8, 9]
b = a[0:7:2]
print(b)
print("------------------列表常见方法--------------------")
# 列表-常见方法
#     1. append() 在列表尾部追加元素          s.append(10086)
#     2. insert() 在指定索引之前,插入该元素    s.insert(0,92)
#     3. remove() 移除列表中第一个匹配到的值    s.remove(75)
#     4. pop()    删除列表中指定索引位置的元素(如果未指定索引,默认删除最后一个) s.pop(2) / s.pop()
#     5. sort()   对列表进行排序(列元素的数据类型一致,才能进行排序)   s.sort()
#     6. reverse() 发转列表元素                               s.reverse()

# list = [1, 2, 3, 4, 5, 6, 7, 8, 9]
# # append()
# list.append("hello")
# print(list)
# # insert()
# list.insert(-1, "world")
# print(list)
# print(list)
# # pop()
# s = list.pop(-1)
# print(s)
# # sort()
# list1 = ["d", "e", "f", "a", "b", "c", "h"]
# list1.sort()
# print(list1)
# # reverse()
# list1.reverse()
# print(list1)
# # remove()
# list.remove("world")

# 案例
#     将用户输入的10个数字 存储到 一个列表中 并将列表中的数字进行排序 输出其中的最小值和最大值 平均值
# sum() ----> 求和   len() 获取元素的个数(列表的长度)

# num_list = []
# for i in range(10):
#     number = int(input("请输入10个数字"))
#     num_list.append(number)
#     num_list.sort()
#     print("最小值:",num_list[0],min(num_list))
#     print("最大值:",num_list[-1],max(num_list))
#     print("平均值:",sum(num_list) / len(num_list))
#     print(num_list)

# 案例
#     合并两个列表中的元素  并对合并的结果进行去重处理(去除列表中的重复元素)
num_list1 = [19,23,54,64,875,20,109,232,123,54]
num_list2 = [55,80,72,35,60,123,54,29,91]

# # 合并列表
# for num in num_list2:
#     num_list1.append(num)
#
# print(num_list1)
#
# # 去重
# new_list = []
# for num  in num_list1:
#     if num not in new_list: #判断元素是否存在于列表中 如果存在 则返回 True 不存在 返回 False
#       new_list.append(num)
# print(new_list)

# 简化版
#     解包:将列表这一类容器解开成一个独立的元素
#     组包:将多个值合并到一个容器
# new_list = [*num_list1, *num_list2]
# # new_list = num_list1+num_list2
# print(new_list)
#
# new_list = []
# for num  in num_list1:
#     if num not in new_list: #判断元素是否存在于列表中 如果存在 则返回 True 不存在 返回 False
#       new_list.append(num)
# print(new_list)

# 案例 生成1-20的平方列表
# 传统方式
# arr = []
# for i in range(1,21):
#     arr.append(i ** 2)
# print(arr)
# # 方式 2
# # 列表推导式----> 就是按照一定的规则快速生成一个列表的方法--->语法格式1:[要插入的值 for i in 序列/列表]
# arr1 = [i ** 2 for i in range(1,21)]
# print(arr1)

# 案例 从一个数字列表中提取所有偶数,并计算其平方 组成一个新的列表
# 列表推导式----> 就是按照一定的规则快速生成一个列表的方法--->语法格式2:[要插入的值 for i in 序列/列表 if 条件]
num = [12,32,45,77,80,92,33,57,97,98,110,111,122]
num1 = [i ** 2 for i in num if i % 2 == 0]

print("所有平方列表为:",num1)
