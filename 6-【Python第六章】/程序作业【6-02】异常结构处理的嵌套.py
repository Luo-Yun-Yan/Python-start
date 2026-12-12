numbers = [1, 2]

try:
    # 这是外层的 try
    try:
        # 这是内层的 try
        n1 = 5 / 0  # 【雷区 1】
    except ZeroDivisionError:
        # 内部捕获
        print("内部除以 0 异常")

    n2 = numbers[2]  # 【雷区 2】

except IndexError:
    # 外部捕获
    print("外层下标越界异常")
