def gcd(a, b):
    """Compute GCD using Euclidean algorithm"""
    while b != 0:
        a, b = b, a % b
    return a


def gcd_recursive(a, b):
    """Recursive version of GCD"""
    if b == 0:
        return a
    return gcd_recursive(b, a % b)
