import streamlit as st

st.set_page_config(
    page_title="Financial Fraud Detection System",
    page_icon="💳",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================
# SIDEBAR
# ==========================

with st.sidebar:

    st.image("app/assets/logo.jpg", width=140)

    st.title("💳 Financial Fraud Detection")

    st.success("🤖 AI Powered Detection")

    st.markdown("---")

    st.subheader("Navigation")

    st.write("""
🏠 Home

🚨 Fraud Prediction

📊 Model Performance

ℹ️ About Project
""")

    st.markdown("---")

    st.subheader("Developer")

    st.write("**Gajanan Dahiwal**")

    st.write("Artificial Intelligence & Data Science")

# ==========================
# MAIN PAGE
# ==========================

st.title("💳 Financial Fraud Detection System")

st.caption("AI Powered Banking Security using Machine Learning")

st.image(
    "app/assets/bank.jpg",width=800
)

st.markdown("---")

st.header("Welcome")

st.write("""
The **Financial Fraud Detection System** is an AI-powered application
that predicts whether a financial transaction is fraudulent or legitimate.

The application uses Machine Learning algorithms trained on financial
transaction data to identify suspicious activities.

Use the sidebar to navigate through different modules of the project.
""")

st.markdown("---")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        "Dataset",
        "84,711"
    )

with col2:
    st.metric(
        "Algorithms",
        "4"
    )

with col3:
    st.metric(
        "Best Model",
        "Random Forest"
    )

with col4:
    st.metric(
        "Accuracy",
        "94.44%"
    )

st.markdown("---")

st.header("Project Features")

left, right = st.columns(2)

with left:

    st.success("✔ Machine Learning Based Fraud Detection")

    st.success("✔ Interactive Prediction System")

    st.success("✔ Multiple ML Algorithms")

    st.success("✔ Streamlit Web Application")

with right:

    st.success("✔ Power BI Dashboards")

    st.success("✔ Business Intelligence")

    st.success("✔ Professional User Interface")

    st.success("✔ Real-Time Prediction")

st.markdown("---")

st.info(
    "👈 Select a page from the left sidebar to start exploring the project."
)