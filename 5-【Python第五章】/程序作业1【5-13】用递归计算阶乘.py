n=int(input('请输入一个整数作为阶乘数:'))
def factorial(n):
    # 终止条件：n=0 时直接返回 1
    if n == 0:
        return 1
    else:
        # 递归：n! = n * (n-1)!，调用自身计算(n-1)!
        return n * factorial(n - 1)

# 测试：计算 n 的阶乘
print(f"{n}!={factorial(n)}")  # 输出: 120 (n!=n*[n-1]*...*1)