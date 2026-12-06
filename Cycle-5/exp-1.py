import calendar as cal

year = int(input("Enter a year: "))
if cal.isleap(year):
    print("Leap Year")
else:
    print("Not a Leap Year")