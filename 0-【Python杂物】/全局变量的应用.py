total = 0  # 全局变量 total（整个程序可见）

def add_num(num):
    global total  # 声明要修改全局变量（关键！）
    total += num  # 修改全局变量

add_num(5)  # 调用函数，total 变为 5
add_num(3)  # 调用函数，total 变为 8
print(f"全局变量 total 的值: {total}")  # 输出全局变量 total 的值: 8