n = int(input("Enter n: "))
for i in range(1, n+1):
    star_pos = [2*i for i in range(3, 3+i)]
    for j in range(1, (2*n)+1):
        if i+j in star_pos:
            print("*",end="")
        else:
            print("-",end="")
    print("\n")