def calculate():
    x = 10              # 局部变量 x（仅在 calculate() 函数内有效）
    y = 20              # 局部变量 y
    print(f"函数内: x={x}, y={y}")  # 正常访问

calculate()             # 调用函数
try:
    print(f"函数外: x={x}, y={y}")  # 正常会报错: NameError (x 和 y 在函数外不可见)
except NameError:
    print('报错: NameError (x 和 y 在函数外不可见)')