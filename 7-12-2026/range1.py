for i in range(1,11):
    print(i)

print("\n")

for i in range(2,11,2):
    print(i)

print('\n')
for i in range(10,0,-1):
    print(i)

print('\n')

for i in range(10,0,-2):
    print(i)

print('\n')
for i in range(1,11):
    if i %2!=0:
        continue
    print(i)

print('\n')
for i in range(1,101):
    if i%5==0:
        continue
    print(i)

num = int(input())
for i in range(1,101):
    if i%5==0:
        continue
    elif i == num:
        break
    print(i)