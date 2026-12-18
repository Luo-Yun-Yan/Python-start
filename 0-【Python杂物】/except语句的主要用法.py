# 1. 捕获所有异常
try:
    # 可能引发异常的代码
    pass
except:
    print("发生了一个异常")

# 2. 捕获指定异常
try:
    # 可能引发异常的代码
    pass
except ValueError:
    print("值错误，请输入有效数字")

# 3. 捕获多个异常
try:
    # 可能引发异常的代码
    pass
except (ValueError, TypeError):
    print("输入类型错误或值无效")

# 4. 捕获异常并获取异常对象
try:
    # 可能引发异常的代码
    pass
except ZeroDivisionError as e:
    print(f"错误详情: {e}")

# 5. 捕获多个异常并获取异常对象
try:
    # 可能引发异常的代码
    pass
except (FileNotFoundError, PermissionError) as e:
    print(f"文件操作失败: {e}")