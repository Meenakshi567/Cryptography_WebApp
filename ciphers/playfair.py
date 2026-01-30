def generate_matrix(key):
    key = key.upper().replace("J", "I")
    used = set()
    matrix = []

    for ch in key + "ABCDEFGHIKLMNOPQRSTUVWXYZ":
        if ch not in used:
            used.add(ch)
            matrix.append(ch)
    return matrix

def position(matrix, ch):
    idx = matrix.index(ch)
    return idx // 5, idx % 5

def prepare_text(text):
    text = text.upper().replace("J", "I")
    pairs = []
    i = 0
    while i < len(text):
        a = text[i]
        b = text[i+1] if i+1 < len(text) else 'X'
        if a == b:
            pairs.append((a, 'X'))
            i += 1
        else:
            pairs.append((a, b))
            i += 2
    return pairs

def encrypt(text, key):
    matrix = generate_matrix(key)
    pairs = prepare_text(text)
    result = ""
    for a, b in pairs:
        r1, c1 = position(matrix, a)
        r2, c2 = position(matrix, b)
        if r1 == r2:
            result += matrix[r1*5 + (c1+1)%5]
            result += matrix[r2*5 + (c2+1)%5]
        elif c1 == c2:
            result += matrix[((r1+1)%5)*5 + c1]
            result += matrix[((r2+1)%5)*5 + c2]
        else:
            result += matrix[r1*5 + c2]
            result += matrix[r2*5 + c1]
    return result

def remove_padding_x(text):
    cleaned = ""
    i = 0
    while i < len(text):
        # Remove X inserted between same letters
        if (
            i > 0 and i < len(text) - 1
            and text[i] == 'X' 
            and text[i-1] == text[i+1]
        ):
            i += 1
            continue
        cleaned += text[i]
        i += 1
    # Remove trailing X if it was added as padding
    if cleaned.endswith('X'):
        cleaned = cleaned[:-1]
    return cleaned

def decrypt(text, key):
    matrix = generate_matrix(key)
    result = ""
    for i in range(0, len(text), 2):
        a, b = text[i], text[i+1]
        r1, c1 = position(matrix, a)
        r2, c2 = position(matrix, b)
        if r1 == r2:
            result += matrix[r1*5 + (c1-1)%5]
            result += matrix[r2*5 + (c2-1)%5]
        elif c1 == c2:
            result += matrix[((r1-1)%5)*5 + c1]
            result += matrix[((r2-1)%5)*5 + c2]
        else:
            result += matrix[r1*5 + c2]
            result += matrix[r2*5 + c1]
    return remove_padding_x(result)

# ----------------------- TEST -----------------------
if __name__ == "__main__":
    print("=== Playfair Cipher ===")
    choice = input("Encrypt or Decrypt (E/D): ").upper()
    text = input("Enter text: ")
    key = input("Enter key: ")

    if choice == 'E':
        result = encrypt(text, key)
        print("Encrypted Text:", result)
    elif choice == 'D':
        result = decrypt(text, key)
        print("Decrypted Text:", result)
    else:
        print("Invalid choice!")
