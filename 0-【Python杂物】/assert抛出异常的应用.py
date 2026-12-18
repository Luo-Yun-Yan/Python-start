try:
    students = int(input("学生总数："))
    groups = int(input("要分成的组数："))
    assert students >= groups, "学生数不能少于组数"
    result = students // groups
    print(f"每组{result}人")
except AssertionError as e:
    print(f"输入错误：{e}")
except:
    print("发生其他错误")