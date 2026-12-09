weight = int(input())
fragile = int(input())
if weight>20:
    print("reject")
elif fragile==1:
    print("Padded packaging")
else:
    print("Standard packaging")