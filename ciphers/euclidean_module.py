def extended_euclidean(a, b):
    """
    Returns gcd(a, b) and coefficients x, y such that:
    ax + by = gcd(a, b)
    """
    if b == 0:
        return a, 1, 0

    gcd, x1, y1 = extended_euclidean(b, a % b)

    x = y1
    y = x1 - (a // b) * y1

    return gcd, x, y


def modular_inverse(a, m):
    """
    Returns modular inverse of a modulo m, if exists
    """
    gcd, x, _ = extended_euclidean(a, m)

    if gcd != 1:
        return None  # inverse does not exist
    return x % m
