import streamlit as st

st.set_page_config(
    page_title="Home",
    page_icon="🏠",
    layout="wide"
)

st.image("app/assets/bank.jpg", width=800)

st.title("🏦 Financial Fraud Detection System")

st.caption("AI Powered Banking Security")

st.markdown("---")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Total Transactions", "84,711")

with col2:
    st.metric("Fraud Transactions", "4,709")

with col3:
    st.metric("Fraud Rate", "5.56%")

with col4:
    st.metric("Best Model", "Random Forest")

st.markdown("---")

st.header("📌 Project Overview")

st.write("""
The Financial Fraud Detection System is an AI-powered solution that
predicts whether a financial transaction is legitimate or fraudulent.

This project combines Machine Learning, Streamlit, and Power BI
to provide real-time fraud prediction and business analytics.
""")

st.markdown("---")

st.header("🎯 Objectives")

col1, col2 = st.columns(2)

with col1:
    st.success("✔ Detect Fraudulent Transactions")
    st.success("✔ Compare Multiple ML Models")
    st.success("✔ Real-Time Fraud Prediction")
    st.success("✔ Improve Financial Security")

with col2:
    st.success("✔ Interactive Streamlit App")
    st.success("✔ Power BI Dashboards")
    st.success("✔ Business Intelligence")
    st.success("✔ Professional User Interface")

st.markdown("---")

st.header("⚙️ Project Workflow")

st.info("""
Dataset

⬇

Data Preprocessing

⬇

Feature Engineering

⬇

SMOTE (Class Balancing)

⬇

Machine Learning Models

⬇

Model Evaluation

⬇

Best Model Selection

⬇

Fraud Prediction

⬇

Power BI Dashboard
""")

st.markdown("---")

st.header("🛠️ Technologies Used")

tech1, tech2, tech3, tech4 = st.columns(4)

with tech1:
    st.success("🐍 Python")

with tech2:
    st.success("🤖 Scikit-Learn")

with tech3:
    st.success("🌐 Streamlit")

with tech4:
    st.success("📊 Power BI")

st.markdown("---")

st.info("👈 Use the sidebar to navigate through the application.")