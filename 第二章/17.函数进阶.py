# -----------------------------------函数-变量作用域---------------------------------
from doctest import debug
from itertools import count

# 全局变量
num = 10


def circle_area(r):
    pi = 3.14
    area = pi * r * r
    return area


print("num = ", num)
c_area = circle_area(10)
print("c_area = ", c_area)
print('---------------------------------------')
# global 关键字
num1 = 1


def fun1():
    global num1  # 函数中将使用全局变量
    num1 = 100  # 修改全局变量num1
    print("num1 = ", num1)


fun1()
print("num1 = ", num1)


# ---------------------------------函数-传参方式------------------------------------
def reg_stu(name, age, gender, city):
    print(f"注册成功,姓名:{name},年龄:{age},性别:{gender},城市:{city}")
    return {"name": name, "age": age, "gender": gender, "city": city}


# 传参方式一: 位置传参
res = reg_stu("杨帅", 18, "男", "武汉")
print(res)

# 传参方式二: 关键字传参 ------> 顺序可以随意
res1 = reg_stu(name="王二", age=18, gender="女", city="河南")
print(res1)
# 传参方式一: 位置参数 + 关键字参数----->位置参数在前 关键字参数在后
res2 = reg_stu("王林", 18, gender="男", city="河南")
print(res2)


# ------------------------------------函数-默认参数--------------------------------------
def reg_stu(name, age, gender, city="深圳"):
    print(f"注册成功.姓名:{name},年龄:{age},性别:{gender},城市:{city}")
    return {"name": name, "age": age, "gender": gender, "city": city}


stu = reg_stu("张三", 18, "男", "武汉")
print(stu)


# ------------------------------------函数-不定长参数(*args)--------------------------------------

def calc_data(*args):
    min_data = min(args)
    max_data = max(args)
    avg_data = sum(args) / len(args)
    return min_data, max_data, round(avg_data, 1)


data = calc_data(10, 20, 30, 40, 50, 60, 70, 80, 90, 100)
print(data)
data = calc_data(100, 200, 300, 400, 500)
print(data)


# ------------------------------------函数-不定长参数-关键字传递(**kwargs)--------------------------------------

def calc_data(*args, **kwargs):
    min_data = min(args)
    max_data = max(args)
    avg_data = sum(args) / len(args)
    if kwargs.get("round"):
        avg_data = round(avg_data, kwargs.get("round"))
    return min_data, max_data, avg_data


data = calc_data(100, 200, 300, 400, round=2, count=0)
print(data)


def show_profile(**kwargs):
    print(type(kwargs), kwargs)
    for key, value in kwargs.items():
        print(f"{key}: {value}")

show_profile(name="林默", role="frontend", city="武汉")


def create_student(name, **extra):
    student = {"name": name}
    student.update(extra)  # 把额外传来的键值对合并进去
    return student


s1 = create_student("张三", chinese=90, math=95)
s2 = create_student("李四", english=88, class_name="高三一班")
print(s1)  # {'name': '张三', 'chinese': 90, 'math': 95}
print(s2)  # {'name': '张三', 'chinese': 90, 'math': 95}


def greet(name, city):
    print(f"你好，来自{city}的{name}")


info = {"name": "王林", "city": "武汉"}
greet(**info)  # 等价于 greet(name="王林", city="武汉")


def demo(a, *args, mode="fast", **kwargs):
    print("a", a)
    print("args", args)
    print("mode", mode)
    print("kwargs", kwargs)


demo(1, 2, 3, mode="safe", debug=True, retry=3)
























