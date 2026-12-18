def discounted_bill(amount, discount):
    return round(amount * (100 - discount) / 100, 2)


def display_bill(bill, prepaid):
    print(f"Discounted bill: {bill:.2f}")
    print(f"Balance due: {max(0, bill - prepaid):.2f}")


if __name__ == "__main__":
    amount = float(input("Bill: "))
    discount = float(input("Discount (%): "))
    prepaid = float(input("Prepaid: "))
    display_bill(discounted_bill(amount, discount), prepaid)
