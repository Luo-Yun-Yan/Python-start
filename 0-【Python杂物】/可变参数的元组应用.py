
def test(*n):
    # 每次步进 2，从第0个开始取两个
    for i in range(0, len(n), 2):
        if i + 1 < len(n): # 防止奇数个时越界
            x = n[i]
            y = n[i+1]
            print(x, y)

test(1, 2, 3, 4) # 输出：1 2 和 3 4