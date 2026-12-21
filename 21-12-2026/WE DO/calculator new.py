number = 0
total = 0
while number!=3:
    print("1. Add number")
    print("2. Subtract number")
    print("3. Exit")
    number = int(input("Enter option: "))
    match number:
        case 1:
            number1 = int(input("Give the number to add: "))
            total = total + number1
            print(f"The total is {total}")
        case 2:
            number1 = int(input("Give the number to subtract: "))
            total = total - number1
            print(f"The total is {total}")
print(f"The total is {total}")