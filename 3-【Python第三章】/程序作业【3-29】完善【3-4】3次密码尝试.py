correct_psw = "Password123"

for i in range(3):
    # 获取用户输入的密码
    user_input = input("请输入密码：")

    # 使用 if-else 结构验证密码
    if user_input == correct_psw:
        print(f"{chr(9989)}验证成功！欢迎进入系统。")
        break
    else:
        print(f"{chr(10060)} 密码错误！请重试。")
        if i < 2:
            print("您还有{}次机会".format(3 - i - 1))
else:
    print("3次机会已过，系统锁定！")