# ⚙️ SETUP GUIDE – Federated Mule Account Detection Demo

This document explains **exactly how to set up and run** the project from scratch on a new machine.

---

## 1️⃣ Prerequisites

- **OS:** macOS / Linux (Windows WSL also fine)
- **Python:** 3.9+  
- **Git:** installed
- **Pip:** comes with Python (check with `pip --version`)

Check Python:

```bash
python3 --version

2️⃣ Clone the Repository
cd ~
git clone <YOUR_REPO_URL> federated-mule-demo
cd federated-mule-demo
(Replace <YOUR_REPO_URL> with your actual GitHub/remote URL.)

3️⃣ Create & Activate Virtual Environment

Create venv:
python3 -m venv .venv

Activate venv (macOS / Linux):
source .venv/bin/activate

You should now see (.venv) at the start of your terminal prompt.

If you ever open a new terminal, you must re-activate:

cd ~/federated-mule-demo
source .venv/bin/activate

4️⃣ Install Dependencies

From inside the project root (federated-mule-demo):

pip install --upgrade pip
pip install -r requirements.txt

If you don’t have a requirements.txt, you can install manually (example):
pip install fastapi uvicorn scikit-learn joblib pandas numpy phe

6️⃣ Run the Federated Learning Simulation

This simulates 3 banks training locally and then performing encrypted, aggregated training via PHE.
It outputs a global model used by the scoring API.

From federated-mule-demo/server:

cd ~/federated-mule-demo/server
python fl_simulation.py

You should see logs like:
	•	Loading local models from banks...
	•	Generating Paillier (PHE) keypair...
	•	Bank 1 encrypted X parameters.
	•	✅ Saved aggregated global model to global_model.joblib

The file global_model.joblib will be created in server/.

The loan_api.py service loads this global_model.joblib as the global fraud model.

⸻

7️⃣ Start the Encrypted Blacklist Service (FHE-style)

This service simulates cross-bank encrypted blacklist queries.

Open Terminal 1:

cd ~/federated-mule-demo
source .venv/bin/activate
cd fhe_service
uvicorn blacklist_service:app --reload --port 9000

You should see:
Uvicorn running on http://127.0.0.1:9000
Application startup complete.

Blacklisted account:
 http://127.0.0.1:9000/check_blacklist?account_id=bad_account_1

 Expected:

 {"is_blacklisted": 1}

 	•	Clean account:
    http://127.0.0.1:9000/check_blacklist?account_id=acc_a_1
    
Expected:
{"is_blacklisted": 0}

8️⃣ Start the Loan Scoring API

This API combines:
	•	The global fraud model (global_model.joblib)
	•	The encrypted blacklist service
	•	Business logic → APPROVE / REVIEW / REJECT

    Open Terminal 2:

    cd ~/federated-mule-demo
source .venv/bin/activate
cd server
uvicorn loan_api:app --reload --port 8000

You should see:
Loading fraud model from: global_model.joblib
Model loaded.
Uvicorn running on http://127.0.0.1:8000

Leave this terminal running as well

9️⃣ Test Everything via Swagger UI

Open your browser and go to:
http://127.0.0.1:8000/docs

✅ 9.1 Health Check
	•	Click GET /health
	•	Click Try it out → Execute

Expected response:
{"status": "ok"}

✅ 9.2 Test a Clean Loan Application

Go to GET /score_loan → Try it out and fill:
account_id:        "acc_a_1"
amount:            1000
merchant_category: "online"
country:           "IN"

Click Execute.

Expected response (sample):

{
  "fraud_prob": 0.0123,
  "is_blacklisted": 0,
  "total_risk": 0.0086,
  "decision": "APPROVE",
  "latency_ms": 5
}

✅ 9.3 Test a Blacklisted / Mule Account

Use the same /score_loan endpoint, change only:
account_id: "bad_account_1"

Expected response (sample):

{
  "fraud_prob": 0.00000006,
  "is_blacklisted": 1,
  "total_risk": 0.30000006,
  "decision": "REJECT",
  "latency_ms": 7
}

This confirms:
	•	The fraud model is working
	•	The blacklist service is integrated
	•	Business rules are applied correctly
	•	Total latency is under 2 seconds

🔁 10️⃣ Restarting / Stopping

Stop a running service:

In each terminal where uvicorn is running:
CTRL + C

Deactivate virtual environment:
deactivate

To run again later, just repeat:

cd ~/federated-mule-demo
source .venv/bin/activate
# Then start services as above
