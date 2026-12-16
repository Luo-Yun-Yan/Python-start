nums = [-5, 3, -2, 7, -1]
sorted_nums = sorted(nums, key=lambda x: abs(x))  # 直接用 Lambda 表达式定义排序规则
print(sorted_nums)  # 输出: [-1, -2, 3, -5, 7]

def abs_key(x):
    return abs(x)  # 计算绝对值
nums = [-5, -2, 7, -1]
sorted_nums = sorted(nums, key=abs_key)  # 将 abs_key() 作为排序规则
print(sorted_nums)  # 输出: [-1, -2, -5, 7]