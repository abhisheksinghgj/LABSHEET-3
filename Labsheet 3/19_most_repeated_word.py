s = input("Enter string: ").split()
most = max(set(s), key=s.count)
print("Most repeated word:", most)