# Simplified Educational AES (XOR-based block cipher style)

BLOCK_SIZE = 16

def pad(text):
    pad_len = BLOCK_SIZE - len(text) % BLOCK_SIZE
    return text + chr(pad_len) * pad_len

def unpad(text):
    return text[:-ord(text[-1])]

def encrypt(plaintext, key):
    plaintext = pad(plaintext)
    key = key.ljust(BLOCK_SIZE)[:BLOCK_SIZE]

    result = ""
    for i in range(len(plaintext)):
        result += chr(ord(plaintext[i]) ^ ord(key[i % BLOCK_SIZE]))

    return result.encode().hex()

def decrypt(ciphertext, key):
    ciphertext = bytes.fromhex(ciphertext).decode()
    key = key.ljust(BLOCK_SIZE)[:BLOCK_SIZE]

    result = ""
    for i in range(len(ciphertext)):
        result += chr(ord(ciphertext[i]) ^ ord(key[i % BLOCK_SIZE]))

    return unpad(result)