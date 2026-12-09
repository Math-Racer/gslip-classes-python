n = int(input())
j = 0
stars = (2*n) - 1
for i in range(n):
    print(" "*j +"*"*stars + " "*j)
    stars = stars-2
    j +=1

