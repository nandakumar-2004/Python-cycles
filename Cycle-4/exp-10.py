def factorial(n):
    fact = 1
    for i in range(1, n + 1):
        fact = fact * i
    return fact

def permutation(n, r):
    return factorial(n) // factorial(n - r)

def combination(n, r):
    return factorial(n) // (factorial(r) * factorial(n - r))

n = int(input("Enter the value of n: "))
r = int(input("Enter the value of r: "))

if n >= r and r >= 0:
    print("Permutation =", permutation(n, r))
    print("Combination =", combination(n, r))
else:
    print("Invalid input")