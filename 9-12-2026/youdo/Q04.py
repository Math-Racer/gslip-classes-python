n = int(input("Grid size: "))
count = 0
for row in range(n):
    for column in range(n):
        if row != column:
            count += 1
print(count)
