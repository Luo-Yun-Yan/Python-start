def dec_to_bin_fraction(num_str, precision=10):
    # 转成 Decimal 防误差
    from decimal import Decimal
    d = Decimal(num_str)

    # 1. 整数部分
    int_part = int(d)
    bin_int = bin(int_part)[2:]  # 去掉 '0b'

    # 2. 小数部分
    frac = d - int_part
    bin_frac = ""
    for _ in range(precision):
        frac *= 2
        bit = int(frac)  # 取整（0 或 1）
        bin_frac += str(bit)
        frac -= bit  # 去掉整数部分，只留小数
        if frac == 0:  # 如果除尽了就提前停
            break

    return f"{bin_int}.{bin_frac}"


print(dec_to_bin_fraction('10.625'))  # 输出: 1010.101