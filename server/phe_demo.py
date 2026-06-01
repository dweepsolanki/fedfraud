from phe import paillier

# 1. Key generation (done by aggregation server)
public_key, private_key = paillier.generate_paillier_keypair()

print("Public key n:", public_key.n)

# Suppose each bank has a simple vector of "model weights"
bank_a_weights = [0.1, 0.2, 0.3]
bank_b_weights = [0.2, 0.1, 0.4]
bank_c_weights = [0.0, 0.3, 0.2]

print("\nPlaintext weights:")
print("Bank A:", bank_a_weights)
print("Bank B:", bank_b_weights)
print("Bank C:", bank_c_weights)

# 2. Each bank encrypts its weights with the public key
enc_a = [public_key.encrypt(w) for w in bank_a_weights]
enc_b = [public_key.encrypt(w) for w in bank_b_weights]
enc_c = [public_key.encrypt(w) for w in bank_c_weights]

print("\nExample ciphertext from Bank A (first weight):")
print(enc_a[0])

# 3. Server homomorphically adds encrypted weights (no decryption yet)
enc_sum = [
    enc_a[i] + enc_b[i] + enc_c[i]
    for i in range(len(bank_a_weights))
]

# 4. Server decrypts only the aggregate
sum_weights = [private_key.decrypt(c) for c in enc_sum]

# 5. Compute average (FedAvg-style)
n_banks = 3
avg_weights = [w / n_banks for w in sum_weights]

print("\nDecrypted sum of weights:", sum_weights)
print("Averaged weights (global model):", avg_weights)