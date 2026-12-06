import csv

players = [
    {'No': 10, 'Name': 'sachin', 'Pos': "ss"},
    {'No': 11, 'Name': 'Neymar', 'Pos': "lwf"},
    {'No': 7, 'Name': 'Ronaldo', 'Pos': "cf"},
    {'No': 8, 'Name': 'Iniesta', 'Pos': "cmf"},
]
fields = ['No', 'Name', 'Pos']
filename = 'india.csv'

with open(filename, mode='w', newline='', encoding='utf-8') as file:
    writer = csv.DictWriter(file, fieldnames=fields)
    writer.writeheader()
    writer.writerows(players)

with open(filename, mode='r', newline='', encoding='utf-8') as file:
    reader = csv.DictReader(file)
    for row in reader:
        print(row)