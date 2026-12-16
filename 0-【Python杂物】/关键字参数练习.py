def print_student_info(**info):          # 打包——**info 表示关键字参数
    for key, value in info.items():      # info 是一个字典，可遍历键值对
        print(f"{key}: {value}")

# 传递多个“参数名=值”形式的参数
print_student_info(姓名="张三", 年龄=20, 专业="经济学")
# 输出：
# 姓名: 张三
# 年龄: 20
# 专业: 经济学

# 扩展用法：若已有一个字典，想将其键值对作为关键字参数传递，可在调用时加“**”解包
student = {"姓名": "李四", "年龄": 19, "班级": "一班"}
print_student_info(**student)  # 解包——等价于传递：姓名="李四", 年龄=19, 班级="一班"