def is_prime(n):
    if n < 2:
        return False
    divisor = 2
    while divisor * divisor <= n:
        if n % divisor == 0:
            return False
        divisor += 1
    return True


def count_numbers(start, end):
    primes = composites = 0
    for n in range(start, end + 1):
        if is_prime(n):
            primes += 1
        elif n > 1:
            composites += 1
    return primes, composites


if __name__ == "__main__":
    start = int(input("Start: "))
    end = int(input("End: "))
    primes, composites = count_numbers(start, end)
    print("Primes:", primes)
    print("Composites:", composites)
