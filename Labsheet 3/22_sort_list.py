lst = list(map(int, input("Enter numbers: ").split()))
print("Ascending:", sorted(lst))
print("Descending:", sorted(lst, reverse=True))