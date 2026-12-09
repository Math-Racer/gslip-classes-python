operator = input("Enter operator: ")
valid_operators = ["+", "-", "*", "/", "%"]
if operator in valid_operators:
    first = input("Enter first number: ")
    second = input("Enter second number: ")
    if operator == "/" or operator == "%":
        if second == "0":
            print("Cannot divide by zero")

    else:

        print(eval(first+operator+second))