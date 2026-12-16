def is_even(n):
    return n % 2 == 0

# 调用函数
num = int(input('请输入一个整数:'))
if is_even(num):
    print(f"{num} 是偶数。")
else:
    print(f"{num} 不是偶数。")