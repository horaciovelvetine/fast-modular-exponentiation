from utils.binary_expansion import binary_expansion
from utils.build_exponent_refs import build_exponent_refs
from utils.collect_expansion import collect_expansion


def fme(a: int, n: int, m: int) -> int:
    """Find the FME results for the provided a: base, n: exponent, m: modulo"""

    if n == 0:  # Handle base cases exponent 0 or 1
        return 1 % m
    elif n == 1:
        return a % m

    # Build Exponent References
    binary = binary_expansion(n)  # get binary expansion
    exponents = build_exponent_refs(a, m, binary)  # pre-calculate exponents

    mult = 1 #accumulator for results
    for expon in collect_expansion(binary, exponents):
        mult *= expon % m
    return mult % m
