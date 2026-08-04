import streamlit as st

st.set_page_config(
    page_title="About",
    page_icon="ℹ️",
    layout="wide"
)

st.image("app/assets/logo.jpg", width=150)

st.title("ℹ️ About Financial Fraud Detection System")

st.markdown("---")

st.header("📌 Project Description")

st.write("""
The **Financial Fraud Detection System** is a Machine Learning based web application
developed to identify fraudulent financial transactions.

The system analyzes customer details, transaction information,
payment methods, device information, and behavioral patterns to
predict whether a transaction is **Fraudulent** or **Legitimate**.

The project integrates Machine Learning, Streamlit, and Power BI
to provide a complete fraud analysis solution.
""")

st.markdown("---")

st.header("🎯 Objectives")

col1, col2 = st.columns(2)

with col1:
    st.success("✔ Detect fraudulent transactions")
    st.success("✔ Improve banking security")
    st.success("✔ Reduce financial loss")

with col2:
    st.success("✔ Compare ML algorithms")
    st.success("✔ Interactive web application")
    st.success("✔ Business Intelligence Dashboard")

st.markdown("---")

st.header("🛠️ Technologies Used")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.info("🐍 Python")

with col2:
    st.info("🤖 Scikit-Learn")

with col3:
    st.info("🌐 Streamlit")

with col4:
    st.info("📊 Power BI")

st.markdown("---")

st.header("🤖 Machine Learning Algorithms")

st.write("""
• Logistic Regression

• Decision Tree

• Random Forest

• Support Vector Machine (SVM)
""")

st.markdown("---")

st.header("📂 Dataset Features")

st.write("""
• Customer Age

• Credit Score

• Account Balance

• Transaction Amount

• Transaction Frequency

• Failed Login Attempts

• Country

• City

• Merchant Category

• Payment Method

• Device Type

• Hour of Day

• Weekend Transaction

• Night Transaction
""")

st.markdown("---")

st.header("🔄 Project Workflow")

st.code("""
Dataset
      │
      ▼
Data Preprocessing
      │
      ▼
Feature Encoding
      │
      ▼
SMOTE
      │
      ▼
Model Training
      │
      ▼
Model Evaluation
      │
      ▼
Best Model Selection
      │
      ▼
Fraud Prediction
      │
      ▼
Power BI Dashboard
""")

st.markdown("---")

st.header("🚀 Future Scope")

st.write("""
• Real-Time Fraud Monitoring

• SMS & Email Alerts

• Explainable AI (XAI)

• Cloud Deployment

• REST API Integration

• Deep Learning Models
""")

st.markdown("---")

st.header("👨‍💻 Developer")

st.success("""
**Gajanan Dahiwal**

Artificial Intelligence & Data Science

Financial Fraud Detection System

Machine Learning | Streamlit | Power BI
""")

st.markdown("---")

st.info("Thank you for exploring the Financial Fraud Detection System.")