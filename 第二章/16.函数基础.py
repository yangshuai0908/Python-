# 函数定义的时候并不会执行 只有在调用函数的时候 函数体的逻辑才会执行 函数必须先定义 后调用
from uuid import MAX


def out_line(item):
    print(item)


out_line(123)


# 函数的参数与返回值
def circle_area(r):
    area = 3.14 * r * r
    return area


c_area = circle_area(123)
print(c_area)


# 计算长方形的面积
def rectangle_area(r, w):
    area = w * r
    return area


r_area = rectangle_area(12, 3)
print(r_area)

# 计算圆的面积
import math


def circle_area(r):
    """
    :param r: 半径
    :return:  圆的面积
    """
    area = math.pi * (r ** 2)
    return area


o_area = circle_area(10)
print(f"{o_area:.2f}")


# 函数的嵌套调用
def function_a():
    print("a...before")  # 1
    function_b()
    print("a...after")  # 5


def function_b():
    print("b...before")  # 2
    function_c()
    print("b...after")  # 4


def function_c():
    print("c...before")  # 3


function_a()
"""
案例:
    1. 定义一个函数 根据传入的低和高 计算三角形面积的函数(三角形=底 * 高  / 2)
    2. 定义一个函数 计算传入的字符串中元音字母的个数(元音字母为aeiouAEIOU)
    3. 定义一个函数 计算传入的班级学员高考成绩列表中成绩的最高分 最低分 平均分(保留1位小数) 并返回
"""
def triangle(e, h):
    res = (e * h) / 2
    return res
triangle_area = triangle(10, 5)
print(triangle_area)


def vowel(srt):
    count = 0
    for ch in srt:
        if ch in "aeiouAEIOU":
            count += 1
    return count

vowel_count = vowel("hdishd")
print("元音字母个数:", vowel_count)

def calc_gaokao_stats(scores):
    if not scores:
        return None
    MAX_SCORE = max(scores)
    MIN_SCORE = min(scores)
    avg_score = sum(scores) / len(scores)
    return MAX_SCORE , MIN_SCORE , avg_score

gaokao_scores = [568.5, 612, 534, 589.5, 601]
highest, lowest, average = calc_gaokao_stats(gaokao_scores)
print(f"最高分: {highest}, 最低分: {lowest}, 平均分: {average}")

def Fraction(item):
    if item >= 90:
        return "A"
    elif item >= 75:
        return "B"
    elif item >= 60:
        return "C"
    elif item < 60:
        return "D"
    else:
        return None

total = Fraction(60)
print(total)  # 输出 C



