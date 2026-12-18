def check_prime(n):
    if n < 2:
        print("Not a Prime Number")
        return
    divisor = 2
    while divisor * divisor <= n:
        if n % divisor == 0:
            print("Not a Prime Number")
            return
        divisor += 1
    print("Prime Number")


if __name__ == "__main__":
    number = int(input("Number: "))
    check_prime(number)
