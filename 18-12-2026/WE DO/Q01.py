try:
    number = float(input("Number: "))
except ValueError:
    print("Please enter a valid number.")
else:
    print(number)
