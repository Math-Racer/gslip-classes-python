n = int(input())
j = 1
spaces = n-1
for i in range(n):
    print(" "*spaces, end='')
    for num in range(j):
        print(num+1,end='')
    print("\n")
    j += 1
    spaces -=1

