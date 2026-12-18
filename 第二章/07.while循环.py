# while 循环
# title = 0
# while title < 10:
#     print("人生苦短,我用python")
#     title += 1
# else :
#     print("循环结束,执行完毕")

# 案例 计算1-100之间的所有偶数的累加之和

total = 0 # 记录累加之和
i = 1     # 循环开始数
while i <= 100:
    if i % 2 == 0:  # 偶数
        total += i
    i  += 1
print(f"1-100之前的所有偶数的累加之和为:{total}")

