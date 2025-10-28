lst = list(map(int, input("Enter numbers: ").split()))
for n in set(lst):
    print(n, ":", lst.count(n))