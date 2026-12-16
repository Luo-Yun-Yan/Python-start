def greet(name="同学"):  # name 为默认参数，默认值为 "同学"
    print(f"你好，{name}！")

# 不传递参数，使用默认值
greet()

# 传递参数，覆盖默认值
greet("小明")