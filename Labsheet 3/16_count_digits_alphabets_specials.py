s = input("Enter string: ")
d = sum(ch.isdigit() for ch in s)
a = sum(ch.isalpha() for ch in s)
sp = len(s) - d - a
print("Alphabets:", a, "Digits:", d, "Specials:", sp)