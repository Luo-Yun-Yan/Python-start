try:
    students = int(input("学生总数: "))
    groups = int(input("要分成的组数: "))

    # 规矩 1：组数不能小于等于 0
    if groups <= 0:
        raise ValueError("组数必须大于 0")

    # 规矩 2：组数不能超过 10
    if groups > 10:
        raise ValueError("组数不能超过 10")

    # 如果代码能走到这里，说明数据完美符合要求
    per_group = students // groups
    print(f"每组 {per_group} 人")

except ValueError as e:  # 捕获 ValueError，并给它起个别名叫 e
    print(f"输入错误: {e}")  # 打印出你刚才 raise 括号里的那句话

# ==========================================
# 写法一：if + raise （最传统，判断非法条件）
# ==========================================
try:
    groups = int(input("【写法一】请输入分组数: "))
    if groups < 1 or groups > 10:
        raise ValueError("组数必须在 1 到 10 之间")
    print("分组成功！")
except ValueError as e:
    print(f"输入错误: {e}")


# ==========================================
# 写法二：assert + and （最标准的断言写法）
# ==========================================
try:
    groups = int(input("\n【写法二】请输入分组数: "))
    # 断言：必须 >= 1 且 <= 10
    assert groups >= 1 and groups <= 10, "组数必须在 1 到 10 之间"
    print("分组成功！")
except AssertionError as e:
    print(f"断言失败: {e}")


# ==========================================
# 写法三：assert + 链式比较 （最优雅的 Python 写法）
# ==========================================
try:
    groups = int(input("\n【写法三】请输入分组数: "))
    # 断言：1 <= groups <= 10
    assert 1 <= groups <= 10, "组数必须在 1 到 10 之间"
    print("分组成功！")
except AssertionError as e:
    print(f"断言失败: {e}")


# ==========================================
# 写法四：assert + in range （适合判断离散范围）
# ==========================================
try:
    groups = int(input("\n【写法四】请输入分组数: "))
    # 断言：groups 必须在 1 到 10 这个范围内
    assert groups in range(1, 11), "组数必须在 1 到 10 之间"
    print("分组成功！")
except AssertionError as e:
    print(f"断言失败: {e}")
