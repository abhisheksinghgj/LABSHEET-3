s = input("Enter string: ")
res = ""
for ch in s:
    if ch.lower() in "aeiou": res += ch.upper()
    elif ch.isalpha(): res += ch.lower()
    else: res += ch
print(res)