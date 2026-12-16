import struct
import os

# 变量赋值
a = 100
b = 0.618
c = 3.1415926
s = "Python 3.15"

# 打开二进制文件进行读写操作
with open("binrand.dat", "wb+") as f:
    # 把数值类型数据打包为字节数据
    bts_a_int = struct.pack("i", a)
    bts_b_float = struct.pack("f", b)
    bts_c_double = struct.pack("d", c)
    # 把字符串用 UTF-8 编码为字节数据
    bts_s_str = s.encode("utf-8")

    # 写入字节数据
    f.write(bts_a_int)
    f.write(bts_b_float)
    f.write(bts_c_double)
    f.write(bts_s_str)

    # 获取数据存储空间大小，所有数据求和就是文件的大小
    # 注意：以字节为单位
    print("a = {:<12} -- {} 字节".format(a, len(bts_a_int)))
    print("b = {:<12} -- {} 字节".format(b, len(bts_b_float)))
    print("c = {:<12} -- {} 字节".format(c, len(bts_c_double)))
    print("s = {:<12} -- {} 字节".format(s, len(bts_s_str)))

    # 获取文件大小
    f.seek(0, os.SEEK_END)
    fsize = f.tell()
    print("文件大小：{} 字节".format(fsize))
    print("-" * 30)

    # 从文件随机读取数据
    # 移动指针到第 4 字节位置，读取 4 字节数据并解包为原始数据
    f.seek(4, os.SEEK_SET)
    dat = f.read(4)
    unpack_dat = struct.unpack("f", dat)
    print(unpack_dat[0])

    # 从当前位置向文件末尾方向移动 8 字节，读取 6 字节数据并解码为原始数据
    f.seek(8, os.SEEK_CUR)
    dat = f.read(6)
    print(dat.decode("utf-8"))

    # 移动指针到文件开头位置，读取 4 字节数据并解包为原始数据
    f.seek(0, os.SEEK_SET)
    dat = f.read(4)
    unpack_dat = struct.unpack("i", dat)
    print(unpack_dat[0])

    # 从文件末尾向文件开头方向移动指针到第 19 字节位置，读取 8 字节数据并解包为原始数据
    f.seek(-19, os.SEEK_END)
    dat = f.read(8)
    unpack_dat = struct.unpack("d", dat)
    print(unpack_dat[0])