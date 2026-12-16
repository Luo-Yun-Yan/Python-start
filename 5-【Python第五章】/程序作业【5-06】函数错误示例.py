# ==========================================
# 错误示例 1：参数数量不匹配（缺少参数）
# ==========================================
def multiply(a, b):
    return a * b

# 报错：TypeError: multiply() missing 1 required positional argument: 'b'
multiply(3)


# ==========================================
# 错误示例 2：参数类型不兼容（字符串与整数）
# ==========================================
def multiply(a, b):
    return a * b

# 报错：TypeError: can't multiply sequence by non-int of type 'str'
multiply(3, 5, 7) # 这里书上印刷可能有误，3个参数传给了2个形参，会报数量错误

# 下面这两个是书上展示的“类型不兼容”：
multiply("a", 3)  # 不报错（字符串与整数相乘是重复字符串："aaa"）
multiply("a", "b") # 报错：字符串相乘无意义，直接报错：TypeError


# ==========================================
# 错误示例 3：函数未定义（先调用，后定义）
# ==========================================
# 报错：NameError: name 'hello' is not defined
hello()

def hello():
    print("Hello!")
