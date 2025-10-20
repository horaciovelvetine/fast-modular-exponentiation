def rosen_fme(a: int, n: int, m: int) -> int:
    """
    Implements Fast Modular Exponentiation (FME) as given in Rosen's Algorithm 5.
    """
    nn = n
    bits = [] # convert n to significant bits...
    # Generate binary expansion of n (LSB first for the loop)
    if nn == 0:
        bits = [0]
    else:
        while nn > 0:
            bits.append(nn % 2)
            nn = nn // 2

    # Rosen 5 Algo Implement Starts
    x = 1  # x will accumulate the result, so that finally x = a^n mod m
    # power is base for successive powers of 2 mod m, starts as a^1 mod m
    power = a % m 
    # For i from 0 to k - 1 where k = len(bits)
    for bit in bits:
        if bit == 1: # only accum truthy bits to x
            x = (x * power) % m
        power = (power * power) % m #raise power across base 2's
    return x
