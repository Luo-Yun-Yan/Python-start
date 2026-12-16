def calculate_sum(*numbers):          # *numbers 表示可变参数
    total = 0                         # numbers 是一个元组，可遍历
    for num in numbers:
        total += num
    return total

# 传递不同数量的参数
print(calculate_sum(1, 2, 3))         # 输出: 6 (参数为 1, 2, 3)
print(calculate_sum(10, 20))          # 输出: 30 (参数为 10, 20)
print(calculate_sum())                # 输出: 0 (无参数)