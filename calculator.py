while True:
    print("\n----- Calculator -----")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Modulus")
    print("6. Exit")

    try:
        choice = int(input("Enter your choice: "))

        if choice == 6:
            print("Exiting calculator...")
            break

        if choice < 1 or choice > 6:
            print("Invalid choice!")
            continue

        a = float(input("Enter first number: "))
        b = float(input("Enter second number: "))

        if choice == 1:
            print("Result:", a + b)

        elif choice == 2:
            print("Result:", a - b)

        elif choice == 3:
            print("Result:", a * b)

        elif choice == 4:
            print("Result:", a / b)

        elif choice == 5:
            print("Result:", a % b)

    except ZeroDivisionError:
        print("Error: Division or modulus by zero is not allowed.")

    except ValueError:
        print("Error: Please enter a valid number.")