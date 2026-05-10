# Function to calculate GCD
def gcd(a, b):
    while b != 0:
        a, b = b, a % b
    return a
# Function to find modular inverse
def mod_inverse(e, phi):
    for d in range(1, phi):
        if (e * d) % phi == 1:
            return d
    return None
# Step 1: Choose two small prime numbers
p = 17
q = 11
# Step 2: Calculate n
n = p * q
# Step 3: Calculate Euler's Totient
phi = (p - 1) * (q - 1)
# Step 4: Choose public exponent e
e = 7
# Ensure e and phi are coprime
if gcd(e, phi) != 1:
    print("e and phi are not coprime")
# Step 5: Calculate private key d
d = mod_inverse(e, phi)
print("Public Key (e, n):", (e, n))
print("Private Key (d, n):", (d, n))
# --------------------------------
# ENCRYPTION FUNCTION
# --------------------------------
def encrypt(message, e, n):
    encrypted = []
    for char in message:
        m = ord(char)   # Convert character to ASCII
        c = (m ** e) % n
        encrypted.append(c)
    return encrypted
# --------------------------------
# DECRYPTION FUNCTION
# --------------------------------
def decrypt(cipher, d, n):
    decrypted = ""
    for c in cipher:
        m = (c ** d) % n
        decrypted += chr(m)
    return decrypted
# Test message
message = "HAMMAD"
print("\nOriginal Message:", message)
# Encrypt
cipher_text = encrypt(message, e, n)
print("Encrypted Message:", cipher_text)
# Decrypt
plain_text = decrypt(cipher_text, d, n)
print("Decrypted Message:", plain_text)
