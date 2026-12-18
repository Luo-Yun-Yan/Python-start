#正确答案:90
#实现方式1
guess = eval(input("请输入猜测的数: "))
if guess == 90:
    print("猜对了")
else:
    print("猜错了")

# 实现方式2
guess = eval(input("请输入猜测的数："))
# 输入的数大于90或小于90都是猜错了
if guess > 90 or guess < 90:
    print("猜错了")
else:
    print("猜对了")