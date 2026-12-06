import csv

filename = "st.csv"
with open(filename, mode="r", newline='', encoding='utf-8') as file:
    csv_reader = csv.DictReader(file)

    for row in csv_reader:
        print(row['NAME'], row['MARK'])