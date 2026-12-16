import random
import os

def genRule():
    lsRule = []
    with open("pwText.txt", "r", encoding="utf-8") as f:
        fsize = f.seek(0, 2)
        for i in range(16):
            index = random.randint(0, fsize - 1)
            f.seek(index, 0)
            ch = f.read(1)
            while ch == " ":
                index = random.randint(0, fsize - 1)
                f.seek(index, 0)
                ch = f.read(1)
            lsRule.append(index)
    lsRule = [str(x) for x in lsRule]
    txtRule = " ".join(lsRule)
    print("\n密码规则已生成:{}".format(txtRule))
    with open("pwRule.txt", "w", encoding="utf-8") as f:
        f.write(txtRule)
    print("规则已写入文件！\n")
    input('按回车键继续...')

def genPassword():
    with open("pwRule.txt", "r", encoding="utf-8") as f:
        txtRule = f.read()
    lsRule = txtRule.split()
    lsRule = [int(x) for x in lsRule]
    with open("pwText.txt", "r", encoding="utf-8") as f:
        pw = ""
        for index in lsRule:
            f.seek(index, 0)
            ch = f.read(1)
            pw = pw + ch
    print("\n已读取密码:{}\n".format(pw))
    input('按回车键继续...')

def menu():
    while True:
        os.system("cls")
        print("--- 主菜单 ---")
        print("1 生成密码规则文件")
        print("2 生成密码并输出")
        print("0 退出")
        choice = input("输入功能 (0~2): ")
        if choice == "1":
            genRule()
        elif choice == "2":
            genPassword()
        elif choice == "0":
            print("\n成功退出程序")
            break
        else:
            print("\n无效的功能，请重新输入！\n")
            input('按回车键继续...')

if __name__ == "__main__":
    menu()