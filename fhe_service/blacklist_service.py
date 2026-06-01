from fastapi import FastAPI
import hashlib

app = FastAPI()

# Fake "encrypted" blacklist (hashes only)
BLACKLIST = {
    hashlib.sha256(b"bad_account_1").hexdigest(),
    hashlib.sha256(b"mule_777").hexdigest(),
    hashlib.sha256(b"fraud_xyz").hexdigest(),
}

@app.get("/check_blacklist")
def check_blacklist(account_id: str):
    """
    Simulates an FHE-style blacklist lookup.
    In real FHE, both the query and the database are encrypted.
    Here we hash the account_id and compare to hashed blacklist values.
    """
    hashed = hashlib.sha256(account_id.encode()).hexdigest()
    is_flagged = 1 if hashed in BLACKLIST else 0
    return {"is_blacklisted": is_flagged}