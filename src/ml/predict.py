import joblib
import sys
import os

sys.path.append(os.path.abspath("."))

from src.data.loader import load_data
from src.data.preprocessor import preprocess_data

print("Loading model...")

model = joblib.load("models/credit_risk_model.pkl")

print("Loading test data...")

_, test_df = load_data()

test_ids = test_df["SK_ID_CURR"]

X_test = preprocess_data(test_df.copy())

if "SK_ID_CURR" in X_test.columns:
    X_test.drop("SK_ID_CURR", axis=1, inplace=True)

pred_probs = model.predict_proba(X_test)[:, 1]

results = test_ids.to_frame()
results["DEFAULT_PROBABILITY"] = pred_probs

results.to_csv("models/predictions.csv", index=False)

print("Predictions saved to models/predictions.csv")