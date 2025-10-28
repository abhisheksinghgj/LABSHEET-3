lst = list(map(int, input("Enter numbers: ").split()))
res = []
for n in lst:
    if n not in res:
        res.append(n)
print(res)