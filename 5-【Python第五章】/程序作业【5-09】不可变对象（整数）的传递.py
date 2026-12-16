def add_one(x):
    x = x + 1               # 修改形参 x（创建新整数对象）
    print(f"函数内 x 的值: {x}（内存地址: {id(x)}）")  # 输出修改后的 x

num = 5
print(f"调用前 num 的值: {num}（内存地址: {id(num)}）")  # 输出原 num
add_one(num)                # 传递 num 的引用（指向整数 5）
print(f"调用后 num 的值: {num}（内存地址: {id(num)}）")  # num 未被修改