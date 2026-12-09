n = int(input())
# j = ((2*n)-1)//2
j = n-1
stars = 1
for i in range(n):
    print(" "*j +"*"*stars + " "*j)
    stars = stars+2
    j -=1
j +=1
stars = stars-2
for i in range(n-1):
    j +=1
    stars = stars-2
    print(" "*j +"*"*stars + " "*j)
