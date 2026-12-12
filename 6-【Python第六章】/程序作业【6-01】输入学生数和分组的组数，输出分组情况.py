# 此程序模拟学生分组活动，演示完整的异常处理流程
print("\n=== 学生分组 ===\n")

try:
    students = int(input("请输入学生总数："))
    groups = int(input("请输入要分成的组数："))
    per_group = students // groups
    remaining = students % groups
except ValueError:
    print("输入错误，请输入正确的数值")
else:
    print(f"每组 {per_group} 人", end="")
    if remaining > 0:
        print(f"，最后 1 组多 {remaining} 人")
    else:
        print()
finally:
    print("分组活动结束！")  # 无论是否异常都会执行
