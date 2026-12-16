try:
    # 1. 尝试执行（危险区）
    age = int(input("请输入年龄: "))
    if age < 0:
        raise ValueError("年龄不能为负数")  # 3. 发现不对，主动引爆

except ValueError as e:
    # 2. 如果发生 ValueError 错误，进这里救场
    print(f"捕获到错误: {e}")

finally:
    # 4. 不管上面咋样，最后都要说拜拜
    print("系统已退出。")