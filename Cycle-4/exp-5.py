power = lambda n: 2 ** n
n = int(input("Enter the number of terms: "))
print("Powers of 2:")
for i in range(n):
    print(power(i), end=" ")