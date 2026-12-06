file1 = open("ip.txt", "r")
file2 = open("op.txt", "w")

lines = file1.readlines()

for i in lines:
    print(i)

for i in range(len(lines)):
    if i % 2 == 0:
        file2.write(lines[i])

file1.close()
file2.close()

print("OUTPUT")
file3 = open("op.txt", "r")
lines2 = file3.readlines()
for i in lines2:
    print(i)

file3.close()