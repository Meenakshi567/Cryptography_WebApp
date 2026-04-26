# modules/sha1_module.py
import hashlib

def generate_hash(text):
    return hashlib.sha1(text.encode()).hexdigest()