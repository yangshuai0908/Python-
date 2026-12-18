# 1. 导入模块    -----> 调用方式:模块名.功能名 /  别名.功能名
# import random
# import random as r
# for i in range(100):
#     # print(random.randint(1, 100))
#     print(r.randint(1, 100))

# 2. 导入模块中的功能 from ... import ...----->调用方式:功能名 / 别名
# from random import randint
# from random import randint as rint
from random import *
for i in range(100):
    print(r.randint(1, 100))