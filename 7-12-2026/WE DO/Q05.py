n = int(input("Enter n"))
a= 0
b = n-1
for i in range(0,n):
    for j in range(0,n):
        if j != a and j !=b:
            print("-", end=' ')
        else:
            print("*", end=' ')
    print('\n')
    a+=1
    b-=1
