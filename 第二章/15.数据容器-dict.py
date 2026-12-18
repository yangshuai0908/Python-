# 字典
# 是靠 键（key） → 值（value） 成对存取，查找速度非常快。
from random import choice

# 创建字典
user = {
    "name": "林墨",
    "role": "frontend",
    "scores": [85, 92, 78]
}
print(user["name"])  # 林墨
print(user["role"])  # frontend
print(user["scores"])  # [85, 92, 78]

empty_dict = {}  # 空字典（注意：{} 是空字典，不是空集合）
also_empty = dict()  # 用 dict() 函数创建空字典
pairs = dict([("a", 1), ("b", 2)])  # 从双元素序列转换 -> {'a': 1, 'b': 2}

print(empty_dict)
print(type(empty_dict))

print(also_empty)
print(type(also_empty))
print(pairs)

# 查、改、增、删操作
# 1. 查
user = {"name": "林默", "level": 1}
print(user["name"])  # 林默 但如果 key 不存在，会直接报 KeyError
print(user.get("city"))  # None；key 不存在时不会报错，更安全
print(user.get("city", "武汉"))  # '武汉'；key 不存在时返回指定的默认值
# 2. 改 与 增（写法一样：有这个 key 就修改，没有就新增）
user["level"] = 2
print(user["level"])  # 修改已存在的 key
user["city"] = "武汉"  # 新增不存在的 key -> {'name': '林默', 'level': 2, 'city': '武汉'}
print(user)
# 3. 删
del user["level"]  # 删除指定 key；不存在会报 KeyError
print(user)
del user["city"]
removed = user.pop("city", None)  # 删除并返回对应 value；找不到返回 None 不报错
print(removed)
user.clear()  # 清空所有键值对变成{}
print(user)
print('---------------------')
# 成员判断与遍历
scores = {"语文": 85, "数学": 92, "英语": 78}

# 1. 判断某个key 是否在字典里(默认查的是 key 不是value)
print("数学" in scores)  # True
print(92 in scores)  # False（92 是 value，不是 key）
print('--------------')
# 2.遍历的三种常见方式
for subject in scores:  # 默认遍历所有 key
    print(subject, scores[subject])  # key value

for val in scores.values():  # 只遍历所有 value：85, 92, 78
    print(val)

for subject, val in scores.items():  # 同时拿到 key 和 value（最推荐，顺便用了元组解包）
    print(f"{subject}: {val}")
print('--------------------------------')
"""
案例:
    开发一个购物车管理系统，实现商品信息的添加、修改、删除、查询功能。系统使用字典结构存储商品数据，通过控制台菜单与用户交互。具体功能如下：
        1. 添加购物车：用户根据提示录入商品名称、以及该商品的价格、数量，保存该商品信息到购物车。
        2. 修改购物车：要求用户输入要修改的购物车商品名称，然后再提示输入该商品的价格、数量，输入完成后修改该商品信息。
        3. 删除购物车：要求用户输入要删除的购物车名称，根据名称删除购物车中的商品。
        4. 查询购物车：将购物车中的商品信息展示出来，格式为："商品名称：xxx，商品价格：xxx，商品数量：xxx"。
        5. 退出购物车
"""
print("欢迎使用购物车管理系统")
shopping_car = {}
menu = """
########购物车##########
#     1. 添加购物车     #
#     2. 修改购物车     #
#     3. 删除购物车     #
#     4. 查询购物车     #
#     5. 退出购物车     #
#######################
"""
# while True:
#     print(menu)
#     choice = input("请选择要执行的操作(1 - 5):")
#
#     match choice:
#         case "1":
#             goods_name = input("请输入商品名称:")
#             goods_price = float(input("请输入商品价格:"))
#             goods_num = int(input("请输入商品数量:"))
#             if goods_name not in shopping_car:
#                 shopping_car[goods_name] = {"price": goods_price, "num": goods_num}
#                 print("商品添加完毕")
#             else:
#                 print("该商品已存在")
#         case "2":
#             goods_name = input("请输入要修改商品名称:")
#             if goods_name not in shopping_car:
#                 print("该商品不存在,请重新选择")
#                 continue
#             goods_price = float(input("请输入要修改商品价格:"))
#             goods_num = int(input("请输入要修改商品数量:"))
#             shopping_car[goods_name] = {"price": goods_price, "num": goods_num}
#             print("商品修改完毕")
#         case "3":
#             goods_name = input("请输入要删除商品名称:")
#             if goods_name not in shopping_car:
#                 print("该商品不存在")
#             else:
#                 del shopping_car[goods_name]
#                 print("商品删除完毕")
#         case "4":
#             for goods_name in shopping_car.keys():
#                 goods_info = shopping_car[goods_name]
#                 print(f"商品名称:{goods_name},商品价格:{goods_info['price']},商品数量:{goods_info['num']}")
#         case "5":
#             print('再见')
#             break
#         case _:
#             print("输入有误")
"""
开发一个教务管理系统，在该系统中可以维护和管理学员的成绩信息，具体需求如下：

    1. 添加学生信息：根据提示录入学生姓名、语文、数学、英语成绩，录入完成保存到系统中。
    2. 修改学生信息：要求输入要修改的学生姓名，然后再提示输入语文、数学、英语成绩，输入完成后修改学员信息。
    3. 删除学生信息：要求输入要删除的学生姓名，根据姓名删除学生信息。
    4. 查询学生信息：要求输入要查询的学生姓名，根据姓名查询学生信息并输出。
    5. 列出所有学生：遍历所有学生信息并输出。
    6. 统计班级成绩：统计班级语文、数学、英语成绩的最高分、最低分、平均分，以及语文、数学、英语最高分和最低分的学员姓名。
    7. 退出系统
"""

score = {}
menulist = """
########购物车###########
#     1. 添加学生信息    #
#     2. 修改学生信息    #
#     3. 删除学生信息    #
#     4. 查询学生信息    #
#     5. 列出所有学生    #
#     6. 统计班级成绩    #
########################
"""
while True:
    print(menulist)
    choice = input("请选择要执行的操作(1 - 6):")
    match choice:
        case "1":
            student_name = input("请输入学生姓名:")
            student_Chinese = float(input("请输入语文成绩:"))
            student_math = float(input("请输入数学成绩:"))
            student_English = float(input("请输入英语成绩:"))
            if student_name not in score:
                score[student_name] = {"Chinese": student_Chinese, "math": student_math,"English": student_English}
                print("学生信息添加完毕")
            else:
                print("该学生信息已存在")
        case "2":
            student_name = input("请输入要修改学生的姓名:")
            if student_name not in score:
                print("该学生不存在,请重新选择")
                continue
            student_Chinese = float(input("请输入要修改语文成绩:"))
            student_math = float(input("请输入要修改数学成绩:"))
            student_English = float(input("请输入要修改英语成绩:"))
            score[student_name] = {"Chinese": student_Chinese, "math": student_math,"English":student_English}
            print("学员信息修改完毕")
        case "3":
            student_name = input("请输入要删除学生姓名:")
            if student_name not in score:
                print("该学生不存在")
            else:
                del score[student_name]
                print("该学员信息删除完毕")
        case "4":
            student_name = input("请输入学生姓名查询:")
            if student_name not in score:
                print("该学生不存在")
            else:
                student_info = score[student_name]
                print(
                    f"学生姓名:{student_name},"
                    f"语文成绩:{student_info['Chinese']},"
                    f"数学成绩:{student_info['math']},"
                    f"英语成绩:{student_info['English']}"
                )
        case "5":
            if not score:
                print("暂无学生成绩信息")
            else:
                for student_name, student_info in score.items():
                    print(
                        f"学生姓名:{student_name},"
                        f"语文成绩:{student_info['Chinese']},"
                        f"数学成绩:{student_info['math']},"
                        f"英语成绩:{student_info['English']}"
                    )
        case "6":
            if not score:
                print("暂无学生成绩信息，无法统计")
            else:
                subjects = [
                    ("语文", "Chinese"),
                    ("数学", "math"),
                    ("英语", "English"),
                ]
                for label, key in subjects:
                    # 取出每个学生的 (该科成绩, 姓名)
                    records = [(info[key], name) for name, info in score.items()]

                    max_val, max_name = max(records, key=lambda item: item[0])
                    min_val, min_name = min(records, key=lambda item: item[0])
                    avg_val = sum(val for val, _ in records) / len(records)

                    print(
                        f"{label} -> "
                        f"最高分: {max_val} ({max_name}), "
                        f"最低分: {min_val} ({min_name}), "
                        f"平均分: {avg_val:.2f}"
                    )
        case "7":
            print('再见!')
            break
        case _:
            print("输入有误!")



























