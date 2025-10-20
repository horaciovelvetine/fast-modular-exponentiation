def binary_expansion(n: int):
    """
    Returns the binary expansion of integer n as a list.
    Most significant bit (MSB) first. Returns [0] for n == 0.
    For negative n raises ValueError.
    """
    if n < 0:
        raise ValueError("Negative integers are not supported")
    if n == 0:
        return [0]
    #iterate over the binary_str return as list of ints
    return [int(bit) for bit in bin(n)[2:]]
