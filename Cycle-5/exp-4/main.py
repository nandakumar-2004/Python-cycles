import palindrome as p

s = input("Enter a string: ")
l = ""
for i in range(len(s)):
    for j in range(i + 1, len(s) + 1):
        sub = s[i:j]
        if p.palindrome(sub):
            if len(sub) > len(l):
                l = sub

print("Longest:", l)