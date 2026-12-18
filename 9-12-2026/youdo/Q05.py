op = input("Operator: ").strip()
if op not in ("+", "-", "*", "/", "%"):
    print("Invalid operator")
else:
    a = int(input("First number: "))
    b = int(input("Second number: "))
    if op in ("/", "%") and b == 0:
        print("Cannot divide by zero")
    elif op == "+":
        print(a + b)
    elif op == "-":
        print(a - b)
    elif op == "*":
        print(a * b)
    elif op == "/":
        print(a / b)
    else:
        print(a % b)
