# 异常的传递
def fun1():
    print("fun1 ... running...")
    try:
        fun2()
    except NameError as e:
        print("在fun1 中捕获到了异常：", e)

def fun2():
    print("fun2 ... running...")
    fun3()

def fun3():
    print("fun3 ... running...")
    print(my_color)

if __name__ == "__main__":
    fun1()
    print("主程序继续正常往下执行~")
