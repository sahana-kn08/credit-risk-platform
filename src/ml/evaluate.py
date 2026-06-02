import joblib
import sys
import os

from sklearn.metrics import roc_auc_score, classification_report

sys.path.append(os.path.abspath("."))

from src.data.loader import load_data
from src.data.preprocessor import preprocess_data

print("Loading model...")

model = joblib.load("models/credit_risk_model.pkl")

train_df, _ = load_data()

X = train_df.drop("TARGET", axis=1)
y = train_df["TARGET"]

X = preprocess_data(X)

pred_probs = model.predict_proba(X)[:, 1]
preds = model.predict(X)

auc = roc_auc_score(y, pred_probs)

print("\nROC-AUC Score:", round(auc, 4))
print("\nClassification Report:")
print(classification_report(y, preds))