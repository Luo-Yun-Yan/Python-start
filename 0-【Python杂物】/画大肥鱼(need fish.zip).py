import turtle
from PIL import Image
import time


# 1. 用 Pillow 库（Python图像处理神器）把原图切成 50 个横条
def slice_image(image_path, slices=50):
    img = Image.open(image_path)
    width, height = img.size
    slice_height = height // slices

    slice_paths = []
    for i in range(slices):
        # 计算每一刀切下去的位置
        top = i * slice_height
        bottom = (i + 1) * slice_height if i != slices - 1 else height
        box = (0, top, width, bottom)

        # 切出这一条
        slice_img = img.crop(box)
        path = f"temp_slice_{i}.gif"
        slice_img.save(path)
        slice_paths.append(path)
    return slice_paths


# 2. 初始化 Turtle 画布
screen = turtle.Screen()
screen.setup(800, 600)
screen.tracer(0)  # 核心技巧：关闭自动刷新，用来做极速渲染
screen.bgcolor("white")

t = turtle.Turtle()
t.penup()
t.hideturtle()

# 3. 获取切好的横条列表
image_path = r"D:\杂物\fish.gif"
try:
    slices_list = slice_image(image_path, 50)
except Exception as e:
    print("请确保你的文件路径正确，且安装了 Pillow 库（在终端输入 pip install Pillow）")
    turtle.done()
    exit()

# 4. 像打印机一样，从下到上（或从上到下）逐行“印”出来
# 为了让鱼是正着的，我们从最后一条开始贴（底部）
for i in range(49, -1, -1):
    path = slices_list[i]
    screen.addshape(path)
    t.shape(path)

    # 计算每一行贴图的位置
    # 因为 turtle 的坐标原点在中心，所以需要将位置向上平移
    y_pos = -200 + (50 - i) * 8
    t.goto(0, y_pos)
    t.stamp()

    screen.update()  # 更新屏幕，立刻显示这一行
    time.sleep(0.03)  # 停顿 0.03 秒，产生“慢慢画”的效果

turtle.done()