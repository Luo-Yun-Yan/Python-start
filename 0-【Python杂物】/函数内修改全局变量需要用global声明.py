# 错误示例（会报 UnboundLocalError）
count = 0  # 全局变量 count

def increment():
    count = count + 1  # 正常报错: UnboundLocalError (count 在函数内被视为局部变量，但未初始化)

try:
    increment()
    print(count)
except UnboundLocalError:
    print('正常报错: UnboundLocalError (count 在函数内被视为局部变量，但未初始化)')

