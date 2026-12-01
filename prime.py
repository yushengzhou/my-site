"""Print the first 100 prime numbers.

No libraries are used: a number is prime when no smaller number greater
than 1 divides it exactly.
"""

HOW_MANY = 100


def is_prime(n):
    """Return True if n is a prime number, False otherwise."""
    if n < 2:
        return False
    divisor = 2
    while divisor * divisor <= n:
        if n % divisor == 0:
            return False
        divisor += 1
    return True


def first_primes(count):
    """Return a list of the first `count` prime numbers."""
    primes = []
    candidate = 2
    while len(primes) < count:
        if is_prime(candidate):
            primes.append(candidate)
        candidate += 1
    return primes


def main():
    primes = first_primes(HOW_MANY)
    for number in primes:
        print(number)
    print("---")
    print("The first", HOW_MANY, "prime numbers, the largest being", primes[-1])


if __name__ == "__main__":
    main()
