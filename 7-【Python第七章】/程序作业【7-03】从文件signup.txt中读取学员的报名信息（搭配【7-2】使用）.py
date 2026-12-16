print("------ 报名情况统计 ------")
with open("signup.txt", "r", encoding="utf-8") as f:
    lines = f.readlines()
    lines = [line.rstrip() for line in lines]
items = []
total = 0
for line in lines:
    orderno, name, money = line.split(",")
    total = total + int(money)
    items.append([orderno, name, money])
items.reverse()
for item in items:
    print(item[0], item[1], item[2])
print("-" * 18)
print("总费用：", total)