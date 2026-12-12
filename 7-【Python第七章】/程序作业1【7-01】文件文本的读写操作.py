# 把字符串存入列表
strs = ["踔厉奋发\n", "笃行不怠\n", "赓续前行\n"]

# 打开文件
f = open("exstr.txt", "w+", encoding="utf-8")

# 字符串写入文件
f.writelines(strs)

# 文件读写位置指针移动到文件开头
f.seek(0, 0)

# 读取数据
s = f.read(2)
line = f.readline()
lines = f.readlines()

# 输出读取结果
print(s)
print(line)
print(lines)

# 关闭文件
f.close()
