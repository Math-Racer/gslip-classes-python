sum = 0
while(True):
    i = int(input())
    if i<0:
        continue
    if i==0:
        break
    sum += i
print(sum)