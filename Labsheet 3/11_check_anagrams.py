a = input("Enter first string: ")
b = input("Enter second string: ")
print("Anagrams" if sorted(a) == sorted(b) else "Not anagrams")