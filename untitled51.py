import hashlib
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
# RSA Key Generation
p = 17
q = 11
n = p * q
phi = (p - 1) * (q - 1)
e = 7
d = mod_inverse(e, phi)
print("Public Key:", (e, n))
print("Private Key:", (d, n))
# MESSAGE
message = "Hello RSA"
# Step 1: Create SHA256 Hash
hash_object = hashlib.sha256(message.encode())
hash_value = int(hash_object.hexdigest(), 16)
print("\nOriginal Message:", message)
print("Hash Value:", hash_value)
# SIGNATURE CREATION
signature = pow(hash_value, d, n)
print("\nDigital Signature:", signature)
# VERIFICATION
verified_hash = pow(signature, e, n)
original_hash_mod = hash_value % n
print("\nVerification Hash:", verified_hash)
print("Original Hash Mod n:", original_hash_mod)
if verified_hash == original_hash_mod:
    print("Signature VERIFIED")
else:
    print("Signature FAILED")
# MODIFY MESSAGE
fake_message = "Hello rsa"
fake_hash = int(hashlib.sha256(fake_message.encode()).hexdigest(), 16)
fake_hash_mod = fake_hash % n
print("\nModified Message:", fake_message)
if verified_hash == fake_hash_mod:
    print("Signature VERIFIED")
else:
    print("Signature FAILED after message modification")

