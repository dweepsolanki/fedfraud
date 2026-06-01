import pandas as pd
import joblib
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from pathlib import Path

# Resolve CSV relative to this file
BASE_DIR = Path(__file__).parent
CSV_PATH = BASE_DIR / "transactions.csv"

df = pd.read_csv(CSV_PATH)

X = df[["amount", "merchant_category", "country"]]
y = df["is_fraud"]

preprocessor = ColumnTransformer(
    transformers=[
        ("num", "passthrough", ["amount"]),
        ("cat", OneHotEncoder(handle_unknown="ignore"), ["merchant_category", "country"]),
    ]
)

model = Pipeline(
    steps=[
        ("preprocessor", preprocessor),
        ("clf", LogisticRegression(max_iter=200)),
    ]
)

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

model.fit(X_train, y_train)

print("Accuracy:", model.score(X_test, y_test))

joblib.dump(model, BASE_DIR / "local_model.joblib")
print("Saved model to", BASE_DIR / "local_model.joblib")