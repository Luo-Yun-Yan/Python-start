loot = ["Gold", "Silver"]
loot.append("Diamond")     # 加到末尾
loot.insert(0, "Ruby")     # 插到最前面
print(loot)                # ['Ruby', 'Gold', 'Silver', 'Diamond']

more = ["Emerald"]
total = loot + more
print(total)