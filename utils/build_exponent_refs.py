def build_exponent_refs(a: int, m: int, binary: list[int]) -> list[int]:
    """
    Build a list of (a**exp) % m for exp in powers of 2 up to length of binary.

    Args:
        a (int): The base number.
        m (int): The modulus.
        binary (list[int]): The binary expansion of the exponent (MSB first).
    """
    exp_refs = []
    # iterate over base 2 exp values
    for exp in [2**k for k in range(len(binary))]:
        exp_refs.append((a**exp) % m)
    exp_refs.reverse()  # follow binary order
    return exp_refs
