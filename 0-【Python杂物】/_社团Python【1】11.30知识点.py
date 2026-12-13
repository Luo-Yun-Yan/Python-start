"""
社团课 11.30
"""

# 一、全景观览：这段时间我们学了什么
# 【第 1 层】让程序能说话
# print() input() 变量 类型转换int() 查看类型type()
# 【第 2 层】让程序能判断
# 布尔值True/False 比较运算符(== != > <  >= <=) 逻辑运算符(and or not) 条件分支语句(if elif else) 嵌套判断
# 【第 3 层】让程序能重复
# for + range(100)   while     break/continue   累加器
# 【第 4 层】让程序能存东西
# 字符串(索引、切片)  列表（增 删 改 查） 字典（键值对）
# 【第 5 层】让程序能复用
# def 定义函数  参数 return返回值
# def greet(name):
#     print("Hello,", name)
# greet("Tom")

# def add(a,b):
#     return a+b
# result = add(1,2)
# print(result)


# 二、今天学什么
# 1. 六个最常用的字符串方法：strip、split、join、replace、find、count（外加 upper / lower）
# 2. f-string：目前最顺手的格式化输出写法


# 三、什么是「方法」
# 东西.方法名（参数）

# 四、六个最常用的字符串方法
# 1.   .strip()去掉首尾空白
# name = input("请输入名字：").strip()
# print("[" + name + "]")
# .lstrip()去掉左边空白
# .rstrip()去掉右边空白
# 注意：.strip()不会去掉中间的空白

# 2.     .split() 把字符串切成列表
# line = "小明,85,杭州"
# parts = line.split(",")
# print(parts)
# print(parts[1])
#
# print("我 爱 学 Python".split())
# 注意：split()切出来的每一项都是字符串

# 3.      .join()  把列表拼成一个字符串
# names = ["小明","小红","小刚"]
# print("、".join(names))
# print(type("、".join(names)))

# 4.      .replace() 替换内容
# text = "我喜欢吃苹果"
# print(text.replace("苹果","香蕉"))
# print("aaa".replace("a","b",2))

# 5.      find()、count()   找位置、找次数
# s = "Hello World"
# print(s.find("o"))
# print(s.count("o"))
# print("World" in s)


# 6.        upper()、lower() 转大小写
# print("Python".upper())
# print("Python".lower())



# 五、f-string：最顺手的格式化
# name = "小明"
# number = 99
# print(f"{name}的成绩是{number}分！")



# 六、要点总结


# 七、课堂练习
# 练习 1（4 分钟）输入清洗
# 要求：让用户输入名字（允许前后带空格），输出清洗后的名字和它的长度。
# （提示：input(...).strip()，len() 在第 4 层学过，忘了就翻上面的回顾）

# 练习 2（5 分钟）拆分一行数据
# 要求：用户输入一行「名字,年龄,城市」，例如 小明,18,杭州；用 split 拆开后，用 f-string 输出：
# 小明今年18岁，来自杭州。
# （提示：split(",") 得到列表，用 parts[0] parts[1] parts[2] 取；不参与计算的话，年龄不必转 int）

# 练习 3（5 分钟）拼回去
# 要求：已有列表 words = ["Python", "真的", "很有趣"]；用 join 把它拼成一句话（中间用空格），再用 f-string 输出：
# 这句话有 3 个词，内容是：Python 真的 很有趣
# （提示：" ".join(words)；词数用 len(words)）

# 练习 4（6 分钟）小统计
# 要求：输入一句话，输出：
# 1) 这句话有多少个字符（不含首尾空格）
# 2) 字母 a 出现了几次
# 3) 这句话里有没有 "Python"（True / False）
# （提示：strip、len、count("a")、in）


# 八、课后小任务
# 把自己中文名字按「姓,名」的格式输入，用 split 拆开、再用 join 拼回「名 姓」，
# 最后用 f-string 输出一句自我介绍，要求身高保留 1 位小数。
