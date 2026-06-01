# FedFraud — Federated Privacy-Preserving Fraud Detection System

> A privacy-preserving federated learning platform for cross-bank mule account detection using Federated Learning, Paillier Partial Homomorphic Encryption (PHE), and encrypted blacklist intelligence.

---

# Overview

FedFraud is a production-style demonstration of a privacy-preserving fraud detection ecosystem designed for the banking and fintech sector.

The platform solves a critical industry problem:

> Banks need collaborative fraud intelligence, but regulations prevent them from sharing raw customer transaction data.

This system enables multiple banks to collaboratively train fraud detection models without exposing any raw transaction data.

The architecture combines:

- Federated Learning (FL)
- Paillier Partial Homomorphic Encryption (PHE)
- FHE-style encrypted blacklist lookup
- Real-time FastAPI fraud scoring

to create a zero-data-leakage fraud intelligence platform.

---

# Core Technologies

## Federated Learning (FL)

Each bank trains its fraud detection model locally using its own private transaction dataset.

Only model weights are shared.

Raw customer data never leaves the bank.

---

## Partial Homomorphic Encryption (PHE)

Model weights are encrypted using the Paillier cryptosystem before transmission.

The aggregation server performs:

- encrypted addition
- Federated Averaging (FedAvg)

directly on ciphertext.

The server never sees any bank’s plaintext model weights.

---

## Encrypted Blacklist Intelligence

Known mule accounts are stored as SHA-256 hashes.

Banks query the blacklist service using hashed identifiers.

No plaintext account identities are transmitted.

---

# Key Features

- Federated Learning across multiple simulated banks
- Paillier homomorphic encryption for secure model aggregation
- Encrypted blacklist lookup service
- Real-time fraud risk scoring API
- Composite ML + blacklist risk calculation
- APPROVE / REVIEW / REJECT decision engine
- FastAPI microservices architecture
- Swagger UI auto-documentation
- Privacy-preserving fraud intelligence
- Zero raw data sharing
- Sub-2-second inference pipeline
- Modular distributed system architecture

---

# Tech Stack

| Category | Technologies |
|---|---|
| Backend | FastAPI, Uvicorn |
| ML/AI | scikit-learn, Logistic Regression |
| Cryptography | python-phe (Paillier), hashlib |
| Data Processing | pandas, numpy |
| Model Persistence | joblib |
| APIs | REST APIs |
| Architecture | Microservices |
| Deployment | Local uvicorn |
| Language | Python 3 |

---

# System Architecture

text id="i7w8ye" Bank A ─┐ Bank B ─┼──► Federated Aggregation Server Bank C ─┘           │                     ▼         Paillier Encrypted FedAvg                     │                     ▼             Global Fraud Model                     │                     ▼           Loan Risk Scoring API                     │                     ▼         Encrypted Blacklist Service 

---

# Workflow

## Step 1 — Local Model Training

Each bank:
- trains its own fraud model
- keeps transaction data private
- exports encrypted model weights

---

## Step 2 — Encrypted Federated Aggregation

The aggregation server:
- receives encrypted weights
- performs homomorphic addition
- computes Federated Averaging
- generates a global fraud model

No individual bank model is exposed.

---

## Step 3 — Real-Time Risk Scoring

The loan scoring API:
- runs ML fraud inference
- queries encrypted blacklist intelligence
- computes composite risk score
- returns decision:
  - APPROVE
  - REVIEW
  - REJECT

---

# Security Features

- Zero raw transaction sharing
- Paillier homomorphic encryption
- SHA-256 hashed blacklist lookup
- Federated architecture isolation
- Timeout-guarded microservice calls
- Privacy-preserving model aggregation
- No hardcoded secrets
- Distributed trust boundaries

---

# API Services

## Loan Scoring API

### Health Check

http id="a2f7my" GET /health 

### Fraud Risk Scoring

http id="j8t6zk" GET /score_loan 

### Parameters

- account_id
- amount
- merchant_category
- country

---

## Blacklist Service

http id="u4s9ek" GET /check_blacklist 

Checks SHA-256 hashed account IDs against encrypted blacklist intelligence.

---

# Example Response

json id="z4r8df" {   "account_id": "acc_a_1",   "fraud_prob": 0.84,   "is_blacklisted": 1,   "total_risk": 0.89,   "decision": "REJECT",   "latency_ms": 812 } 

---

# Folder Structure

text id="r9m4ve" federated-mule-demo/ ├── bank_a/ ├── bank_b/ ├── bank_c/ ├── server/ ├── fhe_service/ ├── ui/ ├── README.md ├── requirements.txt ├── LICENSE └── .gitignore 

---

# Installation & Setup

## Clone Repository

bash id="n7y2sp" git clone https://github.com/YOUR_USERNAME/fedfraud.git cd fedfraud 

## Create Virtual Environment

bash id="m8w6la" python3 -m venv .venv source .venv/bin/activate 

## Install Dependencies

bash id="w3v5fk" pip install -r requirements.txt 

---

# Run Local Training

bash id="v2t8xy" python bank_a/model_train.py python bank_b/model_train.py python bank_c/model_train.py 

---

# Run Federated Aggregation

bash id="b6x3rk" cd server python fl_simulation.py 

---

# Start Blacklist Service

bash id="f9p4as" uvicorn fhe_service.blacklist_service:app --reload --port 9000 

---

# Start Loan Scoring API

bash id="h4r7uq" cd server uvicorn loan_api:app --reload --port 8000 

---

# Open Swagger UI

text id="q8m1lu" http://127.0.0.1:8000/docs http://127.0.0.1:9000/docs 

---

# requirements.txt

text id="e7v3nd" fastapi uvicorn scikit-learn joblib pandas numpy phe requests 

---

# Future Enhancements

- True Fully Homomorphic Encryption (FHE)
- Differential Privacy integration
- PostgreSQL-backed banking nodes
- Docker Compose orchestration
- Kubernetes deployment
- JWT authentication
- Real-time streaming fraud analytics
- Model drift monitoring
- React dashboard frontend
- CI/CD automation
- Differential privacy noise injection

---

# Comparison — Traditional vs FedFraud

| Traditional Fraud Sharing | FedFraud |
|---|---|
| Raw data sharing required | No raw data sharing |
| Centralized data exposure | Federated architecture |
| Privacy risk | Encrypted aggregation |
| Compliance concerns | Privacy-preserving by design |
| Single trust boundary | Distributed trust model |

---

# Repository Topics

text id="g6k4yt" federated-learning homomorphic-encryption fraud-detection fastapi privacy-preserving-ml fintech banking cybersecurity paillier machine-learning microservices aml anti-money-laundering 

---

# Disclaimer

This repository is a research/demo implementation intended to demonstrate privacy-preserving fraud detection concepts using Federated Learning and homomorphic encryption techniques.

It is not production-ready financial infrastructure.

---

# Author

Dweep Solanki  
Cybersecurity • Privacy Engineering • Federated Learning • FinTech • AI Systems

---

# License

This project is licensed under the MIT License.