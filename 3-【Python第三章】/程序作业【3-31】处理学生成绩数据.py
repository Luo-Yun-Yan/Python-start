scores = [85, 92, -1, 78, 65, 101, 90]
print("有效成绩统计：")
valid_count = 0

for score in scores:
    # 跳过无效成绩
    if score < 0:
        print("  → 发现负值，跳过")
        continue
    if score > 100:
        print("  → 发现超过100分，终止处理")
        break
    # 有效成绩处理
    valid_count += 1
    if score >= 90:
        grade = 'A'
    elif score >= 80:
        grade = 'B'
    else:
        grade = 'C'
    print(f"  成绩{score}: 等级{grade}")
else:  # 未触发break时执行
    print("所有数据正常处理完成")
print(f"有效成绩数: {valid_count}")