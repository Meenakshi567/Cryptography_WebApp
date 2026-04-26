from flask import Flask, render_template, request
from modules import shift, affine, vigenere, playfair, miller_rabin,gcd_module, euclidean_module,aes,des
from modules import diffie_hellman, rsa_module, sha1_module, cmac_module
app = Flask(__name__)

# ---------------- HOME ----------------
@app.route("/")
def home():
    return render_template("shift.html", result="")

# ---------------- SHIFT CIPHER ----------------
@app.route("/shift", methods=["GET", "POST"])
def shift_page():
    result = ""
    if request.method == "POST":
        text = request.form["text"]
        shift_val = int(request.form["shift"])
        action = request.form["action"]

        if action == "encrypt":
            result = shift.encrypt(text, shift_val)
        else:
            result = shift.decrypt(text, shift_val)

    return render_template("shift.html", result=result)

# ---------------- AFFINE CIPHER ----------------
@app.route("/affine", methods=["GET", "POST"])
def affine_page():
    result = ""
    if request.method == "POST":
        text = request.form["text"]
        a = int(request.form["a"])
        b = int(request.form["b"])
        action = request.form["action"]

        if action == "encrypt":
            result = affine.encrypt(text, a, b)
        else:
            result = affine.decrypt(text, a, b)

    return render_template("affine.html", result=result)

# ---------------- VIGENERE CIPHER ----------------
@app.route("/vigenere", methods=["GET", "POST"])
def vigenere_page():
    result = ""
    if request.method == "POST":
        text = request.form["text"]
        key = request.form["key"]
        action = request.form["action"]

        if action == "encrypt":
            result = vigenere.encrypt(text, key)
        else:
            result = vigenere.decrypt(text, key)

    return render_template("vigenere.html", result=result)

# ---------------- PLAYFAIR CIPHER ----------------
@app.route("/playfair", methods=["GET", "POST"])
def playfair_page():
    result = ""
    if request.method == "POST":
        text = request.form["text"]
        key = request.form["key"]
        action = request.form["action"]

        if action == "encrypt":
            result = playfair.encrypt(text, key)
        else:
            result = playfair.decrypt(text, key)  # padding X removed internally

    return render_template("playfair.html", result=result)

# ---------------- MILLER–RABIN ----------------
@app.route("/miller", methods=["GET", "POST"])
def miller_page():
    result = ""
    if request.method == "POST":
        try:
            number = int(request.form["number"])
            if miller_rabin.is_prime(number):
                result = f"{number} is PROBABLY PRIME"
            else:
                result = f"{number} is COMPOSITE"
        except ValueError:
            result = "Enter a valid integer"

    return render_template("miller.html", result=result)

# ---------------- GCD ----------------
@app.route("/gcd", methods=["GET", "POST"])
def gcd_page():
    result = ""
    if request.method == "POST":
        try:
            a = int(request.form["a"])
            b = int(request.form["b"])
            result = f"GCD({a}, {b}) = {gcd_module.gcd(a, b)}"
        except ValueError:
            result = "Please enter valid integers"

    return render_template("gcd.html", result=result)

# ---------------- EXTENDED EUCLIDEAN ----------------
@app.route("/euclidean", methods=["GET", "POST"])
def euclidean_page():
    result = ""
    if request.method == "POST":
        try:
            a = int(request.form["a"])
            b = int(request.form["b"])
            gcd, x, y = euclidean_module.extended_euclidean(a, b)

            result = (
                f"gcd({a}, {b}) = {gcd}<br>"
                f"x = {x}, y = {y}<br>"
                f"Verification: {a}({x}) + {b}({y}) = {gcd}"
            )
        except ValueError:
            result = "Please enter valid integers"

    return render_template("euclidean.html", result=result)
# ---------------- AES ----------------
@app.route("/aes", methods=["GET", "POST"])
def aes_page():
    result = ""
    if request.method == "POST":
        text = request.form["text"]
        key = request.form["key"]
        action = request.form["action"]

        if action == "encrypt":
            result = aes.encrypt(text, key)
        else:
            result = aes.decrypt(text, key)

    return render_template("aes.html", result=result)
# ---------------- DES ----------------
@app.route("/des", methods=["GET", "POST"])
def des_page():
    result = ""
    if request.method == "POST":
        text = request.form["text"]
        key = request.form["key"]
        action = request.form["action"]

        if action == "encrypt":
            result = des.encrypt(text, key)
        else:
            result = des.decrypt(text, key)

    return render_template("des.html", result=result)
@app.route("/dh", methods=["GET", "POST"])
def dh_page():
    result = ""
    if request.method == "POST":
        p = int(request.form["p"])
        g = int(request.form["g"])
        a = int(request.form["a"])
        b = int(request.form["b"])

        A = diffie_hellman.generate_keys(p, g, a)
        B = diffie_hellman.generate_keys(p, g, b)

        key1 = diffie_hellman.compute_shared_key(B, a, p)
        key2 = diffie_hellman.compute_shared_key(A, b, p)

        result = f"A={A}, B={B}, Shared Key={key1}"

    return render_template("dh.html", result=result)
@app.route("/rsa", methods=["GET", "POST"])
def rsa_page():
    result = ""
    if request.method == "POST":
        p = int(request.form["p"])
        q = int(request.form["q"])
        e = int(request.form["e"])
        m = int(request.form["m"])

        public, private = rsa_module.generate_keys(p, q, e)
        cipher = rsa_module.encrypt(m, public)
        plain = rsa_module.decrypt(cipher, private)

        result = f"Public={public}, Private={private}, Cipher={cipher}, Decrypted={plain}"

    return render_template("rsa.html", result=result)
@app.route("/sha1", methods=["GET", "POST"])
def sha1_page():
    result = ""
    if request.method == "POST":
        text = request.form["text"]
        result = sha1_module.generate_hash(text)

    return render_template("sha1.html", result=result)
@app.route("/cmac", methods=["GET", "POST"])
def cmac_page():
    result = ""
    if request.method == "POST":
        text = request.form["text"]
        key = request.form["key"]
        result = cmac_module.generate_cmac(text, key)

    return render_template("cmac.html", result=result)
# ---------------- RUN SERVER ----------------
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5080, debug=True)
