# 《今天我下厨》：买食材 → 选炒法 → 选调味 → 看结局。
# 只用前32关的基础知识。井号后的文字可以照着念，不参与运行。


# 一、把做饭步骤定义成函数；定义时先不做，最后调用时才开始。
# bag 是参数，用来接收玩家买到的食材列表。
def cook(bag):
    print("\n食材准备好了：", bag)
    print("1. 先把鸡蛋炒熟盛出，炒软西红柿后再合炒")
    print("2. 西红柿和蛋液一起下锅")
    print("3. 全程大火，刷视频去了")
    way = input("你准备怎样炒（1/2/3）：")
    # input 得到的是文字；不在允许的选项里，就用 while 重新询问。
    while way not in ["1", "2", "3"]:
        way = input("请输入1、2或3：")

    print("\n1. 加一点盐 2. 倒入一大勺糖 3. 加辣椒酱")
    choice = input("最后怎样调味（1/2/3）：")
    while choice not in ["1", "2", "3"]:
        choice = input("请输入1、2或3：")
    # 字典按键查值：选项“1”对应盐，“2”对应糖，“3”对应辣椒酱。
    seasonings = {"1": "盐", "2": "糖", "3": "辣椒酱"}
    seasoning = seasonings[choice]

    # score 保存美味分；burnt 保存是否炒糊。变量先赋初值，再按选择更新。
    score = 0
    burnt = False
    if way == "1":
        score = score + 2
    elif way == "2":
        score = score + 1
    else:
        burnt = True
    # 再把调味分加上去：这是累加，右边算完后再更新左边的 score。
    points = {"盐": 2, "糖": 0, "辣椒酱": 1}
    score = score + points[seasoning]

    print("\n端上桌！调味用了" + seasoning + "，美味分：" + str(score))
    # 按顺序判断，只执行第一个成立的分支。例如炒糊以后，就先判定炒糊。
    if burnt:
        print("【锅底化石】菜已经和锅融为一体，建议送去考古。")
    elif "草莓" in bag:
        print("【水果派卧底】西红柿说：谁把甜品部的同事放进来了？")
    elif seasoning == "糖":
        print("【甜品跨界】鸡蛋甜得沉默了，你给它起名：番茄布丁。")
    elif "辣椒" in bag and seasoning == "辣椒酱":
        print("【火山爆发】双倍辣椒！第一口下饭，第二口找水。")
    elif score >= 4:
        print("【食堂封神】蛋香、番茄多汁，室友连炫三碗饭！")
    else:
        print("【家常下饭】卖相一般，但拌上米饭也能光盘！")


# 二、游戏从这里显示开场；前面的函数要等调用，才执行里面的步骤。
print("========== 胡闹厨房 ==========")
name = input("大厨，请留下你的名字：")
if name == "":
    name = "神秘大厨"
print(name + "，今天的目标是西红柿炒鸡蛋！")
print("最多挑选三次食材，每种买一份。记得买西红柿和鸡蛋。")
foods = ["西红柿", "鸡蛋", "辣椒", "草莓"]
bag = []

# range(1, 4) 依次取1、2、3，最多提供三次挑选机会。
for turn in range(1, 4):
    print("\n第", turn, "次挑选：1.西红柿 2.鸡蛋 3.辣椒 4.草莓 0.开炒")
    choice = input("你想买什么：")
    while choice not in ["0", "1", "2", "3", "4"]:
        choice = input("请输入0到4：")
    # break 结束整个挑选循环，去检查食材是否齐全。
    if choice == "0":
        break
    # 选项从1开始，列表位置从0开始；先转成整数再减一，才能取对名称。
    food = foods[int(choice) - 1]
    if food in bag:
        print("已经买过啦，这次挑选机会跳过。")
        continue
    # append 在列表末尾添加食材，len 计算现在有几种食材。
    bag.append(food)
    print("菜篮子：", bag, "，共", len(bag), "种食材。")

# 三、or 表示任意一项成立就成立：少了西红柿，或者少了鸡蛋，都不能开炒。
if "西红柿" not in bag or "鸡蛋" not in bag:
    print("\n【迷路大厨】食材没买齐！你端着", bag, "宣布：今天先吃泡面。")
else:
    # 把食材交给函数，才真正进入前面定义的做饭步骤。
    cook(bag)
print("========== 厨房打烊 ==========")

# 课堂试玩：依次输入 姓名、1、2、0、1、1，可得到“食堂封神”。
# 每次只改一个选择，再猜结局；请说明哪个变量或列表内容发生了变化。