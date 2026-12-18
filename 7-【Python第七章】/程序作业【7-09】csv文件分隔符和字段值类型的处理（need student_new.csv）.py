import csv

totals = ["合计", 0, 0, 0]

with open("student_new.csv", "r", encoding="utf-8-sig") as csvf:
    rows = csv.reader(csvf, delimiter=",") # 如果文件是逗号，就写逗号
    headers = next(rows)
    print(headers)
    for row in rows:
        print(row)
        for i in range(1, len(headers)):
            totals[i] = totals[i] + float(row[i]) # 手动把人数转 float

print(totals)