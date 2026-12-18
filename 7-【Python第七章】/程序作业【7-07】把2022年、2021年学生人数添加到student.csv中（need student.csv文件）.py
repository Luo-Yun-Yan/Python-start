import csv
import os

newdatas = [
    ["2022", "365.36", "3659.42", "2713.87"],
    ["2021", "333.24", "3496.13", "2605.03"],
]

with open("student.csv", "a+", encoding="utf-8-sig", newline="") as csvf:
    csvf.write('\n')
    writer = csv.writer(csvf)
    writer.writerows(newdatas)
    csvf.seek(0, os.SEEK_SET)  # 文件读写位置指针置于文件开头
    rows = csv.reader(csvf)
    for row in rows:
        print(row)