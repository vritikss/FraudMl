
import streamlit as st
import requests
import pandas as pd
import plotly.express as px
import json

# ------------------------------------------------
# CONFIGURATION
# ------------------------------------------------

import os

API_URL = os.getenv("API_URL", "http://127.0.0.1:8000")

st.set_page_config(
    page_title="FraudLens",
    page_icon="🔍",
    layout="wide"
)

st.title("🔍 FraudLens")
st.caption("AI-Powered Credit Card Fraud Detection System")

# ------------------------------------------------
# API FUNCTIONS
# ------------------------------------------------

def get_transaction_history():
    try:
        response = requests.get(
            f"{API_URL}/transactions",
            timeout=10
        )
        response.raise_for_status()
        return response.json()

    except requests.RequestException:
        return None


def predict_transaction(features):
    try:
        response = requests.post(
            f"{API_URL}/predict",
            json={"features": features},
            timeout=30
        )
        response.raise_for_status()
        return response.json()

    except requests.RequestException as error:
        st.error(f"Prediction API error: {error}")
        return None


# ------------------------------------------------
# SIDEBAR
# ------------------------------------------------

st.sidebar.title("Navigation")

page = st.sidebar.radio(
    "Select section",
    [
        "Dashboard Overview",
        "Fraud Prediction",
        "Transaction History"
    ]
)

# ------------------------------------------------
# FETCH DATABASE RECORDS
# ------------------------------------------------

history_data = get_transaction_history()

if history_data is None:
    st.error(
        "Cannot connect to FraudLens API. "
        "Start FastAPI before using the dashboard."
    )
    st.stop()

transactions = history_data.get("transactions", [])

df = pd.DataFrame(transactions)

if not df.empty:
    df["prediction"] = df["prediction"].astype(str)

# ------------------------------------------------
# PAGE 1: OVERVIEW
# ------------------------------------------------

if page == "Dashboard Overview":

    st.header("System Overview")

    total = len(df)

    fraud_count = (
        int((df["prediction"] == "Fraud").sum())
        if total else 0
    )

    legitimate_count = total - fraud_count

    fraud_rate = (
        fraud_count / total * 100
        if total else 0
    )

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Transactions", total)
    col2.metric("Fraud Detected", fraud_count)
    col3.metric("Legitimate", legitimate_count)
    col4.metric("Fraud Rate", f"{fraud_rate:.2f}%")

    st.subheader("Prediction Distribution")

    if total:
        counts = df["prediction"].value_counts()

        fig = px.pie(
            values=counts.values,
            names=counts.index,
            title="Fraud vs Legitimate Transactions",
            hole=0.4
        )

        st.plotly_chart(fig, use_container_width=True)

    else:
        st.info("No transactions have been analyzed yet.")

# ------------------------------------------------
# PAGE 2: FRAUD PREDICTION
# ------------------------------------------------

elif page == "Fraud Prediction":

    st.header("Analyze a Transaction")

    st.write(
        "Enter the 30 features in the original dataset order."
    )

    st.caption(
        "Time, V1–V28, Amount. "
        "Enter raw, unscaled values."
    )

    feature_text = st.text_area(
        "Transaction features (JSON array)",
        placeholder='[406.0, -2.31, 1.95, ...]',
        height=160
    )

    if st.button("Analyze Transaction", type="primary"):

        try:
            features = json.loads(feature_text)

            if not isinstance(features, list):
                raise ValueError("Input must be a JSON array.")

            if len(features) != 30:
                raise ValueError("Exactly 30 features are required.")

            if any(
                isinstance(x, bool) or
                not isinstance(x, (int, float))
                for x in features
            ):
                raise ValueError("All features must be numeric.")

            result = predict_transaction(features)

            if result:
                st.subheader("Prediction Result")

                probability = result["fraud_probability"]
                prediction = result["prediction"]

                if prediction == "Fraud":
                    st.error("⚠️ Fraudulent transaction detected")
                else:
                    st.success("Legitimate transaction")

                st.metric(
                    "Fraud Probability",
                    f"{probability * 100:.2f}%"
                )

                st.progress(
                    max(0.0, min(1.0, probability))
                )

                st.write(
                    "Transaction ID:",
                    result["transaction_id"]
                )

                st.info(
                    "Prediction saved to PostgreSQL."
                )

        except (ValueError, json.JSONDecodeError) as error:
            st.error(str(error))

# ------------------------------------------------
# PAGE 3: TRANSACTION HISTORY
# ------------------------------------------------

elif page == "Transaction History":

    st.header("Transaction History")

    if df.empty:
        st.info("No transactions found.")

    else:
        display_df = df.copy()

        if "fraud_probability" in display_df.columns:
            display_df["fraud_probability"] = (
                display_df["fraud_probability"] * 100
            ).round(2)

        st.dataframe(
            display_df,
            use_container_width=True,
            hide_index=True
        )

        st.download_button(
            "Download Transaction History CSV",
            data=display_df.to_csv(index=False),
            file_name="fraudlens_transaction_history.csv",
            mime="text/csv"
        )

st.sidebar.divider()
st.sidebar.caption("FraudLens | Credit Card Fraud Detection")
