import pandas as pd
import joblib

model = joblib.load("model/fraud_model.pkl")
encoders = joblib.load("model/label_encoders.pkl")

df = pd.read_csv("C:\\Users\\Lenovo\\OneDrive\\Desktop\\FRAUD_DETECTION\\data\\bank_fraud-selected-columns.csv")

if "fraud_type" in df.columns:
    df = df.drop(columns=["fraud_type"])

df = df.drop(columns=[
    "transaction_id",
    "customer_id",
    "transaction_date",
    "transaction_time"
])

for col in encoders:
    df[col] = encoders[col].transform(df[col])

X = df.drop("is_fraud", axis=1)

sample = X.iloc[[0]]

prediction = model.predict(sample)

print("=" * 60)
print("FINANCIAL FRAUD DETECTION SYSTEM")
print("=" * 60)

print("\nSample Transaction")
print(sample)

print("\nPrediction")

if prediction[0] == 1:
    print("🚨 Fraud Transaction")
else:
    print("✅ Legitimate Transaction")

if hasattr(model, "predict_proba"):
    probability = model.predict_proba(sample)[0][1] * 100
    print(f"\nFraud Probability : {probability:.2f}%")

print("=" * 60)