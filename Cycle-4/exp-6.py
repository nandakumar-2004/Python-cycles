multiple = lambda n: n * 3
n = int(input("Enter the number of terms: "))

print("Multiples of 3:")
for i in range(1, n + 1):
    print(multiple(i), end=" ")