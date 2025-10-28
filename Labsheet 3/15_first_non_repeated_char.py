s = input("Enter string: ")
for ch in s:
    if s.count(ch) == 1:
        print("First non-repeated:", ch)
        break
else:
    print("No unique character")