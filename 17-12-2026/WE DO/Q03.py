def check_prime(n):
    if n < 2:
        return "Not a Prime Number"
    divisor = 2
    while divisor * divisor <= n:
        if n % divisor == 0:
            return "Not a Prime Number"
        divisor += 1
    return "Prime Number"


if __name__ == "__main__":
    number = int(input("Number: "))
    print(check_prime(number))
