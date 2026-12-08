"""Count primes in successive decades up to one million using Eratosthenes' sieve."""

from math import isqrt


def prime_flags(limit):
    flags = bytearray([1]) * (limit + 1)
    flags[:2] = bytes(2)
    for p in range(2, isqrt(limit) + 1):
        if flags[p]:
            start = p * p
            flags[start::p] = bytes((limit - start) // p + 1)
    return flags


def main():
    flags = prime_flags(1_000_000)
    previous = 1
    total = 0
    print("lower_exclusive,upper_inclusive,primes_in_interval,primes_up_to_upper")
    for exponent in range(1, 7):
        upper = 10**exponent
        count = sum(flags[previous + 1 : upper + 1])
        total += count
        print(f"{previous},{upper},{count},{total}")
        previous = upper


if __name__ == "__main__":
    main()
