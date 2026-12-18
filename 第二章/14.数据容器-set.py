# 集合(set)
#     是一种“自动去重、无序、不支持下标取值、可修改的数据容器
#     每次打印顺序可能不一样


# s = {"c","d","d","t","t","c"}
# print(s)
# print(type(s))

# s1 = set() #这才是定义空集合
# # s1 = {} 定义集合 不能为{}  {}表示为字典
# print(s1)
# print(type(s1))

"""
集合常见的方法:
         add(...)      添加元素到集合中                                              s1.add('t')
      remove(...)      移除集合指定元素(指定元素不存在就报错)                            s1.remove('t')
         pop(...)      随机删除集合中的元素并返回                                       e = s1.pop()
       clear(...)      清空集合                                                      s1.clear()
  difference(...)      求取两个集合的差集(包含在第一个集合但不包含在第二个集合的元素)         s1.difference(s2)
       union(...)      求取两个集合的并集                                              s1.union(s2)
intersection(...)      求取两个集合的交集                                               s1.intersection(s2)
"""
s = {"a","b"}
# 增
s.add("c")
s.update(["d","e"]) # 批量添加多个元素（自动去重）
print(s)
print("-----------------")
# 删除
s.remove("d")
s.discard("f") # 安全删除；就算 "Z" 不存在也不会报错（推荐）
s.pop()
s.clear()
print(s)
print('---------------------')
# 查
print("a" in s)

# 集合运算(交集  并集  差集)
a = {1,2,3,4}
b = {3,4,5,6}
print(a & b)  # 交集（都有）：{3, 4}，也可写 a.intersection(b)
print(a | b)  # 并集（合起来去重）：{1, 2, 3, 4, 5, 6}，也可写 a.union(b)
print(a - b)  # 差集（a 有但 b 没有）：{1, 2}，也可写 a.difference(b)
print(a ^ b)  # 对称差集（只在其中一个里出现）：{1, 2, 5, 6}

"""
案例:
    根据提供的班级学生选科情况,完成如下需求:
        1.找出同时选修了法语和艺术的学生
        2.找出同时选修了所有四门课程的学生
        3.找出选修了足球,但是没有选修篮球的学生
        4.统计每一个学生选修的课程数量
"""
# 选修足球学生名单
football_set = {"王林", "曾牛", "徐立国", "遁天", "天运子", "韩立", "厉飞雨", "乌丑", "紫灵"}
# 选修篮球学生名单
basketball_set = {"张铁", "墨居仁", "王林", "姜老道", "曾牛", "王蝉", "韩立", "天运子", "李化元", "厉飞雨", "云露"}
# 选修法语学生名单
french_set = {"许木", "王卓", "十三", "虎咆", "姜老道", "天运子", "红蝶", "厉飞雨", "韩立", "曾牛"}
# 选修艺术学生名单
art_set = {"遁天", "天运子", "韩立", "虎咆", "姜老道", "紫灵"}

print('选修了法语和艺术的学生',french_set & art_set)
print('选修了所有四门课程的学生',football_set & basketball_set & french_set & art_set)
print('选修了足球,没有选修篮球的学生',football_set - basketball_set)

all_students = football_set | basketball_set | french_set | art_set
all_courses = [football_set, basketball_set, french_set, art_set]
for student in sorted(all_students):
    count = 0
    for course in all_courses:
        if student in course:
            count += 1
    print(f"{student}: {count} 门")