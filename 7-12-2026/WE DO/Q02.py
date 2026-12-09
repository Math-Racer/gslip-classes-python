n = int(input("Enter N: "))

for i in range(1, n+1):
    for j in range(1, n+1):
        if i==j:
            print(" "*9, end= ' ')
            continue
        print("(",i,",",j,")", end=" ")
    print("\n")