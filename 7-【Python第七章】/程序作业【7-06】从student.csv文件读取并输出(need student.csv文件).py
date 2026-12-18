import csv

with open("student.csv", "r", encoding="utf-8-sig") as csvf:
    rows = csv.reader(csvf)
    for row in rows:
        print(row)
import csv

with open("student.csv", "r", encoding="utf-8-sig") as csvf:
    rows = csv.reader(csvf)
    headers = next(rows)  # 跳过标题行
    for row in rows:
        print(row)
#csv.writer()函数语法格式
#csv.writer(csvfile, dialect='excel', **fmtparams)