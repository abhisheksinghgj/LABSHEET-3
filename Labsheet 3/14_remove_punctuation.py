import string
s = input("Enter string: ")
for p in string.punctuation:
    s = s.replace(p, "")
print(s)