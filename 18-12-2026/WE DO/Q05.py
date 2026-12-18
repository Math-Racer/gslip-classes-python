for attempt in range(3):
    first = input("First integer: ")
    second = input("Second integer: ")
    try:
        result = int(first) / int(second)
    except ValueError:
        print("Invalid integer")
    except ZeroDivisionError:
        print("Cannot divide by zero.")
    else:
        print("Result:", result)
    finally:
        print("Attempt complete")
