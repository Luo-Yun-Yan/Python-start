# def greet(name):
#     print('Hello', name)
# greet('tom')

# def add(a,b):
#     return a+b
# result=add(1,2)
# print(result)

#1.strip()去掉首尾空白
# name=input('请输入名字：').strip()
# print('['+name+']')
# lstrip()去掉左边空白
# rstrip()去掉右边空白

#strip不会去掉中间部分

#2.split()把字符串切成列表
# line='小明,85,杭州'
# parts=line.split(',')
# print(parts)
# print(parts[1])
# print('我 爱 学python'.split())

#split()切出来的每一项都是字符串

#3.join()把列表拼成一个字符串
# names=['小明','小红','小刚']
# print('、'.join(names))
# print(type('、'.join(names)))

#4.repiace()替换内容
# text='我喜欢吃苹果'
# print(text.replace('苹果','香蕉'))
# print('aaa'.replace('a','b',2))

#5  find()、count()找位置、找次数
# s='Hello World'
# print(s.find('o'))
# print(s.count('o'))
# print('World'in s)

#6  upper()
