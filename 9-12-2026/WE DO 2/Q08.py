age = int(input())
flag = int(input())

if not flag:
    print("Badge required")
elif age>=18:
    print("Access granted")
else:
    print("Age requirement not met")