from fastapi import FastAPI
import joblib
import pandas as pd
import time
import requests

app = FastAPI()

# Path to aggregated global model
MODEL_PATH = "global_model.joblib"

# Blacklist service (FHE-style)
FHE_SERVICE_URL = "http://127.0.0.1:9000/check_blacklist"

print("Loading fraud model from:", MODEL_PATH)
model = joblib.load(MODEL_PATH)
print("Model loaded.")


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/score_loan")
def score_loan(
    account_id: str,
    amount: float,
    merchant_category: str,
    country: str,
):
    start = time.time()

    # 1. Model prediction
    X = pd.DataFrame([{
        "amount": amount,
        "merchant_category": merchant_category,
        "country": country,
    }])

    fraud_prob = float(model.predict_proba(X)[0, 1])

    # 2. Blacklist lookup
    try:
        response = requests.get(
            FHE_SERVICE_URL,
            params={"account_id": account_id},
            timeout=1,
        )
        is_blacklisted = int(response.json().get("is_blacklisted", 0))
    except Exception:
        is_blacklisted = 0

    # 3. Risk aggregation
    base_risk = fraud_prob * 0.7
    blacklist_risk = 0.3 if is_blacklisted == 1 else 0.0
    total_risk = base_risk + blacklist_risk

    # 4. Decision logic (ORDER MATTERS)
    decision = "APPROVE"

    # Rule 1: blacklist = instant reject
    if is_blacklisted == 1:
        decision = "REJECT"

    # Rule 2: high confidence fraud + high amount = reject
    elif fraud_prob >= 0.9 and amount >= 2000:
        decision = "REJECT"

    # Rule 3: high total risk
    elif total_risk > 0.7:
        decision = "REVIEW"

    # Rule 4: medium risk
    elif total_risk > 0.3:
        decision = "REVIEW"

    latency_ms = int((time.time() - start) * 1000)

    return {
        "account_id": account_id,
        "fraud_prob": fraud_prob,
        "is_blacklisted": is_blacklisted,
        "total_risk": total_risk,
        "decision": decision,
        "latency_ms": latency_ms,
    }