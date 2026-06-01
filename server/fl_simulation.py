from pathlib import Path
from phe import paillier
import joblib
import numpy as np

# Paths to each bank's local model
BASE_DIR = Path(__file__).resolve().parent.parent

BANK_MODELS = [
    BASE_DIR / "bank_a" / "local_model.joblib",
    BASE_DIR / "bank_b" / "local_model.joblib",
    BASE_DIR / "bank_c" / "local_model.joblib",
]

print("Loading local models from banks...")
models = [joblib.load(str(path)) for path in BANK_MODELS]
print(f"Loaded {len(models)} models.")

# Each model is a Pipeline; the classifier is the last step named "clf"
clfs = [m.named_steps["clf"] for m in models]

coefs = [clf.coef_.copy() for clf in clfs]         # shape: (1, n_features)
intercepts = [clf.intercept_.copy() for clf in clfs]  # shape: (1,) or (n_classes,)

# Sanity check: all shapes should match
print("Coefficient shapes from banks:", [c.shape for c in coefs])
print("Intercept shapes from banks:", [b.shape for b in intercepts])

# Flatten weights so we can encrypt them as a vector
coef_flat = [c.flatten() for c in coefs]
intercept_flat = [b.flatten() for b in intercepts]

# 1. Generate Paillier keypair (PHE)
print("\nGenerating Paillier (PHE) keypair...")
public_key, private_key = paillier.generate_paillier_keypair()
print("Public key n:", public_key.n)

# 2. Each bank encrypts its weights (coef + intercept) with the public key
enc_banks = []
for i, (cf, it) in enumerate(zip(coef_flat, intercept_flat), start=1):
    vec = np.concatenate([cf, it])  # single vector per bank
    enc_vec = [public_key.encrypt(float(x)) for x in vec]
    enc_banks.append(enc_vec)
    print(f"Bank {i} encrypted {len(enc_vec)} parameters.")

# 3. Aggregation server homomorphically adds encrypted vectors
print("\nAggregating encrypted parameters...")
num_params = len(enc_banks[0])
enc_sum = []
for idx in range(num_params):
    agg = enc_banks[0][idx]
    for b in range(1, len(enc_banks)):
        agg = agg + enc_banks[b][idx]
    enc_sum.append(agg)

# 4. Server decrypts only the aggregated vector
sum_vec = np.array([private_key.decrypt(x) for x in enc_sum], dtype=float)
print("Decrypted sum vector (first 5 params):", sum_vec[:5])

# 5. Compute the average (FedAvg)
n_banks = len(BANK_MODELS)
avg_vec = sum_vec / n_banks
print("Averaged vector (first 5 params):", avg_vec[:5])

# 6. Split back into coef and intercept
n_coef = coef_flat[0].shape[0]
avg_coef_flat = avg_vec[:n_coef]
avg_intercept_flat = avg_vec[n_coef:]

avg_coef = avg_coef_flat.reshape(coefs[0].shape)
avg_intercept = avg_intercept_flat.reshape(intercepts[0].shape)

print("\nGlobal coef shape:", avg_coef.shape)
print("Global intercept shape:", avg_intercept.shape)

# 7. Build global model by copying Bank A's pipeline and replacing weights
global_model = models[0]
global_clf = global_model.named_steps["clf"]

global_clf.coef_ = avg_coef
global_clf.intercept_ = avg_intercept

# 8. Save as global model
OUTPUT_PATH = "global_model.joblib"
joblib.dump(global_model, OUTPUT_PATH)
print(f"\n✅ Saved aggregated global model to {OUTPUT_PATH}")