"""Day 07: Euclid's algorithm, LCM and the prime sieve."""
import math


def gcd(a, b):
    """Greatest common divisor by Euclid's algorithm."""
    a, b = abs(a), abs(b)
    while b:
        a, b = b, a % b
    return a


def lcm(a, b):
    """Least common multiple. Zero input gives zero."""
    if a == 0 or b == 0:
        return 0
    return abs(a // gcd(a, b) * b)   # divide first to keep numbers small


def sieve(limit):
    """Return all primes <= limit."""
    if limit < 2:
        return []
    is_prime = [True] * (limit + 1)
    is_prime[0] = is_prime[1] = False
    for p in range(2, math.isqrt(limit) + 1):
        if is_prime[p]:
            # smaller multiples were already removed by smaller primes
            for multiple in range(p * p, limit + 1, p):
                is_prime[multiple] = False
    return [i for i, flag in enumerate(is_prime) if flag]


if __name__ == "__main__":
    pairs = [(48, 18), (7, 5), (100, 75)]
    for a, b in pairs:
        # cross-check our result with the standard library
        assert gcd(a, b) == math.gcd(a, b)
        print(f"gcd({a},{b})={gcd(a, b)} lcm={lcm(a, b)}")
    print(sieve(30))
    # Expected output:
    # gcd(48,18)=6 lcm=144
    # gcd(7,5)=1 lcm=35
    # gcd(100,75)=25 lcm=300
    # [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]
