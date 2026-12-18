try:
    age = int(input("Age: "))
    if age < 18:
        raise ValueError("Age must be 18 or above.")
except ValueError as error:
    print(error)
else:
    print("Eligible")
