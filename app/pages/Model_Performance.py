import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Model Performance",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Model Performance Dashboard")
st.caption("Machine Learning Model Evaluation")

st.markdown("---")

# Replace these values with your actual model results
performance = pd.DataFrame({
    "Algorithm": [
        "Logistic Regression",
        "Decision Tree",
        "Random Forest",
        "Support Vector Machine"
    ],
    "Accuracy": [
        0.9444,
        0.8972,
        0.9618,
        0.9526
    ],
    "Precision": [
        0.93,
        0.89,
        0.97,
        0.95
    ],
    "Recall": [
        0.91,
        0.87,
        0.95,
        0.93
    ],
    "F1 Score": [
        0.92,
        0.88,
        0.96,
        0.94
    ]
})

best = performance.loc[performance["Accuracy"].idxmax()]

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Best Model", best["Algorithm"])

with col2:
    st.metric("Best Accuracy", f"{best['Accuracy']*100:.2f}%")

with col3:
    st.metric("Algorithms", "4")

with col4:
    st.metric("Dataset", "84,711")

st.markdown("---")

st.subheader("🏆 Accuracy Comparison")

fig = px.bar(
    performance,
    x="Algorithm",
    y="Accuracy",
    color="Algorithm",
    text=performance["Accuracy"].apply(lambda x: f"{x*100:.2f}%")
)

fig.update_traces(textposition="outside")

fig.update_layout(
    height=500,
    xaxis_title="Algorithm",
    yaxis_title="Accuracy",
    showlegend=False
)

st.plotly_chart(fig, use_container_width=True)

st.markdown("---")

st.subheader("📈 Precision Comparison")

fig2 = px.line(
    performance,
    x="Algorithm",
    y="Precision",
    markers=True
)

st.plotly_chart(fig2, use_container_width=True)

st.markdown("---")

st.subheader("📋 Model Performance Table")

st.dataframe(
    performance.style.format({
        "Accuracy": "{:.2%}",
        "Precision": "{:.2f}",
        "Recall": "{:.2f}",
        "F1 Score": "{:.2f}"
    }),
    use_container_width=True
)

st.markdown("---")

st.subheader("🤖 Algorithms Used")

left, right = st.columns(2)

with left:
    st.success("✔ Logistic Regression")
    st.success("✔ Decision Tree")

with right:
    st.success("✔ Random Forest")
    st.success("✔ Support Vector Machine (SVM)")

st.markdown("---")

st.subheader("🔄 Model Training Workflow")

st.info("""
Dataset

⬇

Data Cleaning

⬇

Feature Encoding

⬇

Train-Test Split

⬇

SMOTE (Class Balancing)

⬇

Train Multiple Algorithms

⬇

Model Evaluation

⬇

Best Model Selection

⬇

Save Model (.pkl)
""")

st.markdown("---")

st.success("✅ The best-performing model is automatically saved as 'fraud_model.pkl'.")