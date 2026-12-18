n = int(input("请输入正整数："))
if n < 2:
    print("不是素数")
else:
    for i in range(2, int(n**0.5) + 1):  # 优化循环范围
        if n % i == 0:
            print(f"{n}不是素数")
            break
    else:
        print(f"{n}是素数")