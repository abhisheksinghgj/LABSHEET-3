a = input("Enter first string: ")
b = input("Enter second string: ")
print("Rotations" if len(a)==len(b) and b in a+a else "Not rotations")