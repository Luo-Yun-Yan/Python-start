# 初始的字典数据
scores = {"小明": 85, "小红": 92, "小刚": 78}


# ================= 要求 2：定义求平均分的函数 =================
def average(score_dict):
    if not score_dict:
        return 0
    total = 0
    for score in score_dict.values():
        total += score
    return total / len(score_dict)


# ================= 要求 1：循环查询成绩 =================
print("--- 成绩查询系统启动 ---")
print("（提示：直接按回车键退出查询）\n")

while True:
    name = input("请输入你要查询的同学名字: ")

    # 去除输入的首尾空格
    name = name.strip()

    # 设置退出条件：如果什么都没输，直接按了回车，就退出
    if name == '':
        print("已退出查询系统。")
        break

    # 开始查询
    result = scores.get(name)

    if result is not None:
        print(f"{name}的成绩是：{result} 分")
    else:
        print("查无此人，请检查名字是否输入正确。")

    print("-" * 30)  # 打印分割线

# ================= 要求 3：调用函数并格式化打印平均分 =================
print("\n--- 成绩单统计 ---")
avg_score = average(scores)
print(f"全班平均分是：{avg_score:.1f} 分")