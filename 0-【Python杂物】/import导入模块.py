# 1. 直接导入整个模块
import math  # 导入 math 模块
radius = 5
area = math.pi * math.pow(radius, 2)  # 调用 math 模块的 pi 和 pow() 函数
print(f"圆面积: {area:.2f}")  # 输出
# 圆面积: 78.54

# 2. 导入模块中的特定功能
from math import sqrt  # 导入 sqrt() 函数
circumference = sqrt(25) * 4  # 直接用 sqrt() 计算平方根（等价于 5 * 4）
print(f"正方形周长: {circumference}")  # 输出
# 正方形周长: 20

# 3. 给模块/功能起别名
import math as m  # 别名 m 代替 math
radius = 5
area = m.pi * m.pow(radius, 2)  # 用 m 代替 math 调用函数
print(f"圆面积: {area:.2f}")  # 输出
# 圆面积: 78.54