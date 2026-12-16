def print_welcome(name):
    """输出欢迎信息，无返回值"""
    print(f"欢迎，{name}同学！")  # 无 return 语句

# 调用函数并尝试接收返回值
result = print_welcome("小明")
print(result)  # 输出: None (因为函数没有返回值)