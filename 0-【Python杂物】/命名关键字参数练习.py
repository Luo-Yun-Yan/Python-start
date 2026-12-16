# 用*作为分隔符，后面的参数为命名关键字参数
def check_score(*courses, subject, score):
    print(f"检查{subject}成绩: {score}分")

# 必须通过“参数名=值”传递 subject 和 score
check_score("数学", "英语", subject="语文", score=90)
# 输出为“检查语文成绩: 90分”
# 若不指定参数名，则会报错
# check_score("数学", "语文", 90)  # 错误：缺少关键字参数 subject 和 score