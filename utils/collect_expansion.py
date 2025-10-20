def collect_expansion(binary: list[int], exponents: list[int]) -> list[int]:
    """
    Collects the exponents corresponding to '1' bits in the binary expansion.

    Args:
        binary (list[int]): Binary expansion of the exponent (MSB first).
        exponents (list[int]): Precomputed values (a^(2^k) % m) aligned with binary.
    """
    mults = []
    for i in range(len(binary)):
        value = binary[i]
        if value == 1:
            mults.append(
                exponents[i]
            )  # Collect the exponent reference if that bit is set
    return mults
