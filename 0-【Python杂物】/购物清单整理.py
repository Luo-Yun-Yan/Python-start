# 1. 初始购物车清单
cart = ["apple", "milk", "bread"]
cart.append("egg")
cart.remove("milk")

print(f"当前清单: {cart}")
print("\n--- 开始购物 ---")

# 2. 循环买买买
while True:
    # 接收输入
    user_input = input("请输入你想买的商品(直接回车结束购物): ")

    # 清洗首尾空格
    user_input = user_input.strip()

    # 退出条件
    if user_input == '':
        print("购物结束！")
        break

    # 【核心过滤逻辑】
    # 原理：允许字母(含汉字)、数字、或者空格。
    is_valid = True
    for char in user_input:
        # 如果发现既不是字母数字，也不是空格的字符（即标点符号）
        if not (char.isalnum() or char.isspace()):
            is_valid = False
            break

    # 如果包含非法标点，提示错误并重新输入（continue 会跳过本次循环后面所有的代码）
    if not is_valid:
        print("【错误】商品名不能包含特殊标点符号，请重新输入！")
        continue

    # 判断商品是否已经存在
    if user_input in cart:
        print(f"【{user_input}】已经在清单里了")
    else:
        cart.append(user_input)
        print(f"【{user_input}】已加入")

# 3. 最终打印购物清单
print("\n--- 最终购物清单 ---")
for index, item in enumerate(cart, start=1):
    print(f"{index}. {item}")