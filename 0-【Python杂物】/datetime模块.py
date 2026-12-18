# 5.5.2 datetime 模块
# 1. 导入模块
from datetime import datetime, date, timedelta  # 无须额外安装，Python自带

# 2. 核心功能与示例
# (1) 获取当前时间
# datetime.now()返回当前的日期和时间（精确到微秒）。
# 示例如下。
now = datetime.now()
print(now)  # 输出：2025-08-05 10:17:43.123456（具体时间随运行时刻变化）

# (2) 格式化时间（转字符串）
# 用strftime()方法将时间对象转为指定格式的字符串（如“年-月-日 时:分:秒”）。
# 常用格式符如下。
# %Y：四位年份（如2025）。
# %m：两位月份（01~12）。
# %d：两位日期（01~31）。
# %H：24小时制小时（00~23）。
# %M：分钟（00~59）。
# %S：秒（00~59）。
# 示例如下。
now = datetime.now()
formatted_time = now.strftime("%Y-%m-%d %H:%M:%S")
print(formatted_time)  # 输出：2025-08-05 10:17:43

# (3) 解析时间字符串（转时间对象）
# 用strptime()方法将字符串转为时间对象（需要匹配格式符）。
# 示例如下。
time_str = "2025-07-01 08:00:00"
parsed_time = datetime.strptime(time_str, "%Y-%m-%d %H:%M:%S")
print(parsed_time)  # 输出：2025-07-01 08:00:00

# (4) 计算时间差
# 用timedelta对象表示时间间隔（如1天、2小时），结合使用datetime()计算两个时间的差值。
# 计算2025年7月1日到2025年8月5日的天数差，代码如下。
start = datetime(2025, 7, 1)    # 构造开始时间（年,月,日）
end = datetime(2025, 8, 5)      # 构造结束时间
delta = end - start             # 计算时间差（timedelta对象）
print(delta.days)               # 输出：35（7月有31天，31-1+5=35天）

# (5) 获取日期/时间的部分值
# 通过时间对象的属性直接获取年、月、日等信息。
# 示例如下。
now = datetime.now()
print(now.year)   # 输出：2025（年份）
print(now.month)  # 输出：8（月份）
print(now.day)    # 输出：5（日期）
print(now.hour)   # 输出：10（小时）