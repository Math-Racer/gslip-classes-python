sum = 0
start = int(input("Enter start: "))
stop = int(input("Enter stop: "))
for i in range(start, stop+1):
    j = 2
    isPrime = False
    while (i%j!=0):
        j+=1
        if j==i:
            isPrime = True
            break
    if isPrime:
        sum+=i
print(sum)