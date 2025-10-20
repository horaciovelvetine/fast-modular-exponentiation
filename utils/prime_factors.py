def prime_factors(n):
    """Finds the prime factorization of the provided number n (int)"""

    if n < 1 or n == 1:
        return []  # cannot be factored...

    factors = []

    while n % 2 == 0:  # factor out 2
        factors.append(2)
        n //= 2

    # if composite, n has a prime divisor less than or equal to sqrt(n)
    # from pg 258
    div = 3
    while (div * div) <= n:
        while n % div == 0:
            factors.append(div)
            n //= div
        div += 2

    # any factor n remaining which is greater than 1 is a prime factor
    if n > 1:
        factors.append(n)

    return factors
