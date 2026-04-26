# modules/diffie_hellman.py

def generate_keys(p, g, private_key):
    public_key = pow(g, private_key, p)
    return public_key

def compute_shared_key(other_public, private_key, p):
    return pow(other_public, private_key, p)