def add(*args):
    """This function adds any number of integer arguments."""
    total = 0
    for i in args:
        total = total + i
    return total

print("Sum =", add(10, 20))
print("Sum =", add(10, 20, 30))
print("Sum =", add(5, 10, 15, 20))

print("Docstring:", add.__doc__)