# 一、上节课回顾
a = " 11,22,33,44,Aa "
print(a.strip())    # 去掉首尾空格
print(a.split(",")) # 按分隔符切成列表
print(type(a.split(",")))
print("".join(a))   # 把切的列表拼回字符串
print(type("".join(a)))
print(a.replace('1','2')) # 把a换成b
print(a.find('4'))  # 找第一次出现的位置
print(a.count('4'))     # 找出现的次数
print(a.upper())    #转大写
print(a.lower())    #转小写

b = "小明"
c = "100"
print(f"{b}考了 {c}分！")

print(a)

# 二、今天学什么
# 1. 六个常用函数：sum、max、min、len、abs、round
# 2. 两种排序：sorted() 和 sort()
# 3. 两种遍历配合：enumerate（带编号）和 zip（两列表配对）

# 真实用途：
# - 处理排行榜、销量榜数据：sorted 排序后切前几名，一行出结果。
# - 处理报表统计数据：总分、最高分、最低分、平均分，就是 sum / max / min / len 的组合。
# - 处理带序号的清单：订单列表、点名册、排行榜，「第几名」用 enumerate 顺手就出。
# - 执行两列数据配对：姓名和分数、商品和价格，读了表格以后用 zip 一一对上。


# 三、六个常用函数
scores = [85, 92, 78, 96, 61]
total = 0
for x in scores:
    total += x
print(total)

print(sum(scores))  # 求和
print(max(scores))  # 最大值
print(min(scores))  # 最小值
print(len(scores))  #长度

avg = sum(scores) / len(scores)
print(f"平均分：{avg}")

print(abs(-7))  # 绝对值
print(round(3.1415926, 2))
print(round(1.5))   # .5 前为奇数，进一位
print(round(2.5))   # .5 前为偶数，前一位不变
print(round(3.5))   # .5 前为奇数，进一位


# 四、排序：sorted() 与 sort()
nums = [3, 1, 4, 2, 5]
new_nums = sorted(nums,reverse = True) # 返回新列表并排序，原来的列表不变
print(nums)
print(new_nums)

nums.sort() # 原地排序
print(nums)



# 五、enumerate：遍历时带编号
names = ['a', 'b', 'c', 'd', 'e']
# for i in range(len(names)):
#     print(i + 1,names[i])
for i,name in enumerate(names, 1):
    print(f"{i}.{name}")



# 六、zip：两个列表配对
names = ["小明", "小红"]
scores2 = [85, 92, 78]
for name,score in zip(names, scores2):
    print(f"{name}:{score}分")



# 七、课堂练习
# 练习 1（4 分钟）成绩统计
# 要求：scores = [85, 92, 78, 96, 61]，用内置函数输出总分、最高分、最低分、平均分（保留 1 位小数）。
# （提示：sum / max / min / len，输出用上节课的 f-string 保留小数）

# 练习 2（4 分钟）前三名
# 要求：把成绩从高到低排序，用 enumerate 输出前三名，格式：
# 第1名：96分
# 第2名：92分
# 第3名：85分
# （提示：sorted(..., reverse=True) 加切片 [:3]，再 enumerate(..., 1)）

# 练习 3（4 分钟）成绩配对
# 要求：names = ["小明", "小红", "小刚"]，scores = [85, 92, 78]；用 zip 逐行输出「小明：85分」，最后输出一句「三人平均 85.0 分」。
# （提示：zip 遍历；平均分用 sum(scores) / len(scores)）

# 练习 4（5 分钟）数据清洗
# 要求：data = ["85", "92", "abc", "78"]；把能转成数字的挑出来求和，遇到转不了的跳过并提示。
# （提示：for 遍历 + append 到新列表；s.isdigit() 判断字符串是不是纯数字，不是就跳过——这是字符串方法，和上节课的 strip、count 是一家人）

# 练习 5（5 分钟）小挑战：找差距
# 要求：给一个成绩列表，输出「最高分与最低分之差」，以及每个成绩与平均分之差（保留 1 位小数，用 abs 取绝对值）。
# （提示：max - min；循环里算 score - avg 再 abs，输出用 f-string）






































# 参考答案

# 练习 1
# scores = [85, 92, 78, 96, 61]
# print("总分：", sum(scores))
# print("最高分：", max(scores))
# print("最低分：", min(scores))
# print(f"平均分：{sum(scores) / len(scores):.1f}")

# 练习 2
# scores = [85, 92, 78, 96, 61]
# top3 = sorted(scores, reverse=True)[:3]
# for i, score in enumerate(top3, 1):
#     print(f"第{i}名：{score}分")

# 练习 3
# names = ["小明", "小红", "小刚"]
# scores = [85, 92, 78]
# for name, score in zip(names, scores):
#     print(f"{name}：{score}分")
# print(f"三人平均 {sum(scores) / len(scores):.1f} 分")

# 练习 4
# data = ["85", "92", "abc", "78"]
# nums = []
# for s in data:
#     if s.isdigit():
#         nums.append(int(s))
#     else:
#         print(f"跳过无效数据：{s}")
# print("总和：", sum(nums))

# 练习 5
# scores = [85, 92, 78, 96, 61]
# avg = sum(scores) / len(scores)
# print("最高与最低之差：", max(scores) - min(scores))
# for score in scores:
#     print(f"{score} 与平均分相差 {abs(score - avg):.1f} 分")
