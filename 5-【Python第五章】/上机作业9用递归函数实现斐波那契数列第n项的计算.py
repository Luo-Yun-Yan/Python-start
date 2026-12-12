n=int(input('请输入一个整数为斐波那契数列的项数:'))
def fibonacci(n):
    # 终止条件:如果是第1项或第2项，直接返回 1
    if n == 1 or n == 2:
        return 1
    # 递归规则:第 n 项 = 第 n-1 项 + 第 n-2 项
    else:
        return fibonacci(n - 1) + fibonacci(n - 2)

#验证n的结果
result = fibonacci(n)
print(f"当n={n}时，斐波那契数列的结果为: {result}")