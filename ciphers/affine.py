def mod_inverse(a, m=26):
    for i in range(m):
        if (a * i) % m == 1:
            return i
    return None


def encrypt(text, a, b):
    result = ""
    for ch in text.upper():
        if ch.isalpha():
            x = ord(ch) - 65
            result += chr((a * x + b) % 26 + 65)
        else:
            result += ch
    return result


def decrypt(text, a, b):
    a_inv = mod_inverse(a)
    if a_inv is None:
        return "Invalid key: 'a' has no modular inverse"

    result = ""
    for ch in text.upper():
        if ch.isalpha():
            x = ord(ch) - 65
            result += chr((a_inv * (x - b)) % 26 + 65)
        else:
            result += ch
    return result
