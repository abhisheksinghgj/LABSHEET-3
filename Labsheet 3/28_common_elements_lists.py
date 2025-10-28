a = set(map(int, input("Enter list 1: ").split()))
b = set(map(int, input("Enter list 2: ").split()))
print("Common elements:", list(a & b))