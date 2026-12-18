valid = 0
for order in range(1, 5):
    try:
        quantity = int(input(f"Order {order} quantity: "))
    except ValueError:
        print("Invalid integer")
        continue
    if 1 <= quantity <= 10:
        valid += 1
        print("Accepted:", quantity)
    else:
        print("Quantity out of range")
print("Valid orders:", valid)
