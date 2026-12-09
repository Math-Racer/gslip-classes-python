n = int(input())
# j = ((2*n)-1)//2
j = n-1
stars = 1
k = 1
print(" "*j +"*"*stars + " "*j)
for i in range(0,n-2):
    stars = stars+2
    j -=1
    print(" "*j +"*"+ " "*k +"*" + " "*j)
    k+=2
print("*"*((2*n)-1) )
