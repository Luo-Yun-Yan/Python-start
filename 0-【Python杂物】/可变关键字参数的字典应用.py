def test(**kwargs):
    kwargs["new_key"] = "新加的数据" # 字典是可以被修改的！
    print(kwargs)

test(a=1)
# 输出结果：{'a': 1, 'new_key': '新加的数据'}