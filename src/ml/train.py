import joblib

from lightgbm import LGBMClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import roc_auc_score, classification_report

import sys
import os

sys.path.append(os.path.abspath("."))

from src.data.loader import load_data
from src.data.preprocessor import preprocess_data

print("Loading data...")

train_df, _ = load_data()

X = train_df.drop("TARGET", axis=1)
y = train_df["TARGET"]

print("Preprocessing data...")

X = preprocess_data(X)

X_train, X_valid, y_train, y_valid = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

print("Training LightGBM model...")

model = LGBMClassifier(
    n_estimators=100,
    learning_rate=0.05,
    random_state=42,
    class_weight="balanced"
)

model.fit(X_train, y_train)

pred_probs = model.predict_proba(X_valid)[:, 1]
preds = model.predict(X_valid)

auc = roc_auc_score(y_valid, pred_probs)

print("\nROC-AUC Score:", round(auc, 4))
print("\nClassification Report:")
print(classification_report(y_valid, preds))

joblib.dump(model, "models/credit_risk_model.pkl")

print("\nModel saved successfully!")