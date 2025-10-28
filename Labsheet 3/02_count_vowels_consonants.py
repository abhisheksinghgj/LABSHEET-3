s = input("Enter string: ").lower()
v = sum(1 for ch in s if ch in "aeiou")
c = sum(1 for ch in s if ch.isalpha() and ch not in "aeiou")
print("Vowels:", v, "Consonants:", c)