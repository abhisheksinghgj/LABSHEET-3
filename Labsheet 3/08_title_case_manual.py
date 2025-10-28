s = input("Enter sentence: ")
words = s.split()
for i in range(len(words)):
    words[i] = words[i][0].upper() + words[i][1:].lower()
print(" ".join(words))