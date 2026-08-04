import streamlit as st
import pandas as pd
import joblib

st.set_page_config(
    page_title="Fraud Prediction",
    page_icon="🚨",
    layout="wide"
)

st.image("app/assets/frau.jpg", width=800)

st.title("🚨 Financial Fraud Prediction")

st.write("Fill in the transaction details below to predict whether the transaction is Fraudulent or Legitimate.")

model = joblib.load("model/fraud_model.pkl")
encoders = joblib.load("model/label_encoders.pkl")

df = pd.read_csv("C:\\Users\\Lenovo\\OneDrive\\Desktop\\FRAUD_DETECTION\\data\\bank_fraud-selected-columns.csv")

if "fraud_type" in df.columns:
    df = df.drop(columns=["fraud_type"])

st.markdown("---")

st.subheader("👤 Customer Information")

col1, col2, col3 = st.columns(3)

with col1:
    customer_age = st.number_input("Customer Age", min_value=18, max_value=100, value=30)

with col2:
    credit_score = st.number_input("Credit Score", min_value=300, max_value=900, value=650)

with col3:
    account_balance = st.number_input("Account Balance", min_value=0.0, value=5000.0)

st.markdown("---")

st.subheader("💳 Transaction Information")

col1, col2, col3 = st.columns(3)

with col1:
    transaction_amount = st.number_input("Transaction Amount", min_value=0.0, value=1000.0)

with col2:
    transaction_freq_monthly = st.number_input("Monthly Transaction Frequency", min_value=0, value=10)

with col3:
    failed_attempts = st.number_input("Failed Login Attempts", min_value=0, value=0)

st.markdown("---")

st.subheader("🌍 Transaction Details")

col1, col2, col3 = st.columns(3)

with col1:
    hour_of_day = st.slider("Hour of Day", 0, 23, 12)

    is_weekend = st.selectbox(
        "Weekend",
        ["No", "Yes"]
    )

with col2:
    is_night_transaction = st.selectbox(
        "Night Transaction",
        ["No", "Yes"]
    )

    country = st.selectbox(
        "Country",
        sorted(df["country"].unique())
    )

with col3:
    city = st.selectbox(
        "City",
        sorted(df["city"].unique())
    )

st.markdown("---")

st.subheader("💰 Payment Information")

col1, col2 = st.columns(2)

with col1:
    merchant_category = st.selectbox(
        "Merchant Category",
        sorted(df["merchant_category"].unique())
    )

with col2:
    payment_method = st.selectbox(
        "Payment Method",
        sorted(df["payment_method"].unique())
    )

device_type = st.selectbox(
    "Device Type",
    sorted(df["device_type"].unique())
)

st.markdown("---")

if st.button("🔍 Predict Fraud", use_container_width=True):

    weekend = 1 if is_weekend == "Yes" else 0
    night = 1 if is_night_transaction == "Yes" else 0

    input_data = pd.DataFrame([{
        "hour_of_day": hour_of_day,
        "is_weekend": weekend,
        "is_night_transaction": night,
        "country": encoders["country"].transform([country])[0],
        "city": encoders["city"].transform([city])[0],
        "merchant_category": encoders["merchant_category"].transform([merchant_category])[0],
        "payment_method": encoders["payment_method"].transform([payment_method])[0],
        "device_type": encoders["device_type"].transform([device_type])[0],
        "customer_age": customer_age,
        "credit_score": credit_score,
        "account_balance": account_balance,
        "transaction_amount": transaction_amount,
        "transaction_freq_monthly": transaction_freq_monthly,
        "failed_attempts": failed_attempts
    }])

    prediction = model.predict(input_data)[0]

    st.markdown("---")

    if prediction == 1:
        st.error("🚨 Fraud Transaction Detected")
        st.warning("Risk Level: HIGH")
        st.write("**Recommendation:** Block the transaction and verify the customer's identity.")
    else:
        st.success("✅ Legitimate Transaction")
        st.info("Risk Level: LOW")
        st.write("**Recommendation:** Transaction can be processed safely.")

    if hasattr(model, "predict_proba"):
        probability = model.predict_proba(input_data)[0][1] * 100

        st.progress(int(probability))

        st.metric(
            "Fraud Probability",
            f"{probability:.2f}%"
        )