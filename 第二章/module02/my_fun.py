# __all__ 指定from... import * 导入的是哪些功能
__all__ = ['log_separator1', 'log_separator2', 'log_separator3', 'log_separator4']



# 常量名称全部为大写
PI = 3.1415926
NAME = "黑马"


def log_separator1():
    print("- " * 30)


def log_separator2():
    print("+ " * 30)


def log_separator3():
    print("# " * 30)


def log_separator4():
    print("* " * 30)

if __name__ == '__main__':
    log_separator1()