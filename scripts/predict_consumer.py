import joblib
import pandas as pd
from alert_handler import save_alert

# Load trained model & scaler
model = joblib.load("../models/lr.joblib")
scaler = joblib.load("../models/lr_scaler.joblib")

def preprocess(event):
    df = pd.DataFrame([event])
    X = df.drop(["customerID"], axis=1, errors="ignore")

    # Encode categorical
    for col in X.select_dtypes(include="object").columns:
        X[col] = X[col].astype("category").cat.codes

    # Scale numeric
    X[X.columns] = scaler.transform(X)
    return X

def predict(event, threshold=0.7):
    X = preprocess(event)
    prob = model.predict_proba(X)[0][1]
    if prob > threshold:
        print(f"⚠️ High churn risk: {event['customerID']} ({prob:.2f})")
        save_alert(event["customerID"], prob)
    else:
        print(f"✅ Low churn risk: {event['customerID']} ({prob:.2f})")

