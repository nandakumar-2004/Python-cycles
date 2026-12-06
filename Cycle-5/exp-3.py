import datetime

tod = datetime.date.today()
yest = tod - datetime.timedelta(days=1)
tom = tod + datetime.timedelta(days=1)
print("Yesterday:", yest)
print("Today:", tod)
print("Tomorrow:", tom)