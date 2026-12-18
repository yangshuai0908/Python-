try:
    print("-----------------")
    # print(my_name)
    # print(1 / 0)
    print("abc"[10])
    print("-----------------")
# except NameError as e:  # 捕获的是 NameError 类型的异常
# except ZeroDivisionError as e:  # 捕获的是 ZeroDivisionError 类型的异常
except IndexError as e:  # 捕获的是 IndexError 类型的异常
    print("程序运行报错 错误信息: ", e)
finally:
    print("释放资源~")
