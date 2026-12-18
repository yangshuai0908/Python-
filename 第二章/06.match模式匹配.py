# match...case 模式匹配:工作日程安排
day = input("请输入星期几(1-7):")

match day:
    case "1":
        print("周一:")
    case "2":
        print("周二:")
    case "3":
        print("周三:")
    case "4":
        print("周四:")
    case "5":
        print("周五:")
    case "'6' | '7'":
        print("双休:")
    case _:
        print("输入有误")

# 案例 实现一个计算器 + - * / 运算 用户输入需要运算的两个数以及运算符之后 就可以进行计算
#
num1 = int(input("请输入第一个数字"))
calculate = input("请输入运算符(+-*/)")
num2 = int(input("请输入第二个数字"))

match calculate:
    case "+":
        print("结果为:",num1 + num2)
    case "-":
        print("结果为:",num1 - num2)
    case "*":
        print("结果为:",num1 * num2)
    case "/":
        if num2 == 0:
            print("除数不能为零")
        else:
            print("结果为:",num1 / num2)
    case "_":
        print("输入有误")


