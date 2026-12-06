class bank:
    def __init__(self, name, acc, type, bal):
        self.name = name
        self.acc = acc
        self.type = type
        self.bal = bal

    def display(self):
        print("NAME:", self.name)
        print("ACC NUMBER:", self.acc)
        print("TYPE:", self.type)
        print("BALANCE:", self.bal)

    def deposit(self, amount):
        self.bal = self.bal + amount

    def displaybal(self):
        print("Balance:", self.bal)

    def withdraw(self, amount):
        if self.bal - amount >= 0:
            self.bal = self.bal - amount
            print("Balance:", self.bal)
        else:
            print("Insufficient balance, withdraw is unsuccesful")
            print("Balance:", self.bal)


b = bank("Nandakumar", "005167257372", "Savings", 17500)
b.display()
a = int(input("ENTER DEPOSIT AMOUNT:"))
b.deposit(a)
b.displaybal()
c = int(input("MONEY WITHDRAWAL:"))
b.withdraw(c)