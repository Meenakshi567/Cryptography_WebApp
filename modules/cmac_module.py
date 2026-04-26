# modules/cmac_module.py

from modules.aes import encrypt

def generate_cmac(message, key):
    # simple chaining using AES encryption
    blocks = [message[i:i+16] for i in range(0, len(message), 16)]
    prev = "0" * 16

    for block in blocks:
        combined = ""
        for i in range(len(block)):
            combined += chr(ord(block[i]) ^ ord(prev[i % len(prev)]))

        prev = encrypt(combined, key)[:16]

    return prev