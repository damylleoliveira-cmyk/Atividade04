n = int(input())
fat = 1
while n:
    fat *= n
    n -= 1
print(fat)