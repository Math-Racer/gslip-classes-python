num = int(input())
sum = 0
while (num!=0):
    temp = num%10
    sum += temp
    num = num//10
    print(temp)

print("The sum is ", sum )