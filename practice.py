import csv
import re


csvFile = "C:\\Users\\\\Downloads\\customers-100.csv"
rows = []


with open(csvFile, mode='r', encoding='utf-8') as file:
    csvreader = csv.reader(file)
    for row in csvreader:
        rows.append(row)
    print("finished reading")
    print('\n')

for row in rows:
    if 'Index' in row:
        continue
    numbers = re.search(r'[\+1|(0-9)+]+[-|\.]?[0-9]+[-|\.]?[0-9]+[-|\.]?[0-9]+x?[0-9]+', str(row))
    email   = re.search(r'[A-z0-9]+@[A-z]+[-|\.|\/]?[A-z0-9]+\.[A-z]+', str(row))
    print(email, '\n')
    print(numbers)

lessthan10 = []

for row in rows:
    if len(row[2]) < 10:
        print(f'Name: {row[2]} This name is less than 10 characters')
        lessthan10.append(row[2])
print(lessthan10)

for i in rows:
    if 'Index' in i:
        continue
    print(f'Name: {i[2]} {i[3]}, Email: {i[9]}, Website: {i[11]}')


print("finished printing")

