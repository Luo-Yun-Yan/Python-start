sum = 0
cnt = 0
while True:
    s = input("输入一个数，以回车键结束：")
    if s == "":
        break
    sum += eval(s)
    cnt += 1
ave = sum / cnt
print(f"和为{sum}，平均值为{ave:.2f}")