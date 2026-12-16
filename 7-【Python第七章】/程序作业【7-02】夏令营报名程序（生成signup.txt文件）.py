print("------ 夏令营报名系统 ------")
with open("signup.txt", "w", encoding="utf-8") as f:
    cnt = 0
    while True:
        name = input("姓名：")
        if name in ["q", "Q"]:
            break
        money = input("费用：")
        cnt = cnt + 1
        orderno = format(cnt, "0>4")
        term = orderno + "," + name + "," + money + "\n"
        f.write(term)
        print("报名信息保存成功！")