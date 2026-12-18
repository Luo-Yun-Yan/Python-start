n = 1
while n <= 3:
    guess = eval(input("请输入猜测的数："))
    if guess == 90:
        print("恭喜，猜对了")
    elif guess > 90:
        print("遗憾，太大了")
    else:
        print("遗憾，太小了")
    n += 1