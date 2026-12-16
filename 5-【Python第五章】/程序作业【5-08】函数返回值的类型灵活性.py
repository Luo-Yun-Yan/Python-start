def get_operation(op):
    """根据 op 返回对应的运算函数"""
    if op == "+":
        def add(a, b):
            return a + b
        return add  # 返回函数对象（未调用）
    elif op == "*":
        def multiply(a, b):
            return a * b
        return multiply  # 返回函数对象（未调用）
    else:
        return None  # 无效操作返回 None

# 调用 get_operation() 获取加法函数，再调用该函数
add_func = get_operation("+")
sum_result = add_func(3, 5)  # 等价于调用 add(3, 5)
print(sum_result)