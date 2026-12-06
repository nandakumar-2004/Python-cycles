def is_prime(n):
    if n <= 1:
        return False
    for i in range(2, n):
        if n % i == 0:
            return False
    return True

n = int(input("Enter the position of prime number: "))

count = 0
num = 2

while count < n:
    if is_prime(num):
        count = count + 1
    if count < n:
        num = num + 1

print("The", n, "th prime number is:", num)