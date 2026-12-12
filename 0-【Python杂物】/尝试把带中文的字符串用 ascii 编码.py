# 尝试把带中文的字符串用 ascii 编码
text = "你好 Python"

# 默认就是 errors='strict'
try:
    text.encode('ascii')
except UnicodeEncodeError as e:
    print(e)
    # 输出：报错了！ 'ascii' codec can't encode characters in position 0-1: ordinal not in range(128)