import csv

with open("student.csv", "r", encoding="utf-8-sig") as csvf:
    rows = csv.DictReader(csvf)  # 第一行字段值作为字典的键
    for row in rows:
        print(row)