"""Print the first 100 prime numbers, using only the standard library."""

HOW_MANY = 100


def is_prime(candidate: int, smaller_primes: list[int]) -> bool:
    """Return True if `candidate` is prime, given every prime below it.

    `smaller_primes` must be in increasing order. Any composite number has a
    prime factor no larger than its square root, so once a prime p with
    p * p > candidate shows up, no factor can be left and we can stop early.
    """
    for prime in smaller_primes:
        if prime * prime > candidate:
            return True
        if candidate % prime == 0:
            return False
    return True


def first_primes(count: int) -> list[int]:
    """Return the `count` smallest primes, in increasing order."""
    primes: list[int] = []
    candidate = 2
    while len(primes) < count:
        if is_prime(candidate, primes):
            primes.append(candidate)
        candidate += 1
    return primes


def print_numbered(primes: list[int]) -> None:
    """Print each prime on its own line, preceded by its position."""
    for position, prime in enumerate(primes, start=1):
        print(f"{position:3d}: {prime}")


def main() -> None:
    print_numbered(first_primes(HOW_MANY))


if __name__ == "__main__":
    main()
