import streamlit as st
import requests

st.set_page_config(page_title="Fraud Detection App", page_icon="🕵️")
st.title("🕵️ Fraud Transaction Detection App (via FastAPI)")

st.markdown("""
This app predicts whether a transaction is **Fraudulent (1)** or **Not Fraud (0)**  
using a trained **Random Forest Classifier**, served via **FastAPI backend**.
""")

# Sidebar inputs
st.sidebar.header("Enter Transaction Details")

amount = st.sidebar.number_input("Transaction Amount ($)", min_value=0.0, max_value=10000.0, step=10.0)
transaction_type = st.sidebar.selectbox("Transaction Type", ["payment", "transfer", "withdrawal", "deposit"])
account_age_days = st.sidebar.slider("Account Age (days)", 0, 5000, 365)
location = st.sidebar.selectbox("Location", ["USA", "India", "UK", "Germany", "Canada"])
time_of_day = st.sidebar.selectbox("Time of Day", ["morning", "afternoon", "evening", "night"])

# API URL (local FastAPI server)
API_URL = "http://127.0.0.1:8000/predict"

if st.sidebar.button("Predict Fraud?"):
    payload = {
        "amount": amount,
        "transaction_type": transaction_type,
        "account_age_days": account_age_days,
        "location": location,
        "time_of_day": time_of_day
    }
    try:
        response = requests.post(API_URL, json=payload)
        if response.status_code == 200:
            result = response.json()
            if result["prediction"] == 1:
                st.error(f"⚠️ This transaction is predicted as **FRAUD** ({result['result']})")
            else:
                st.success(f"✅ This transaction is predicted as **NOT FRAUD** ({result['result']})")
        else:
            st.error("❌ API Error. Could not get prediction.")
    except Exception as e:
        st.error(f"⚠️ Could not connect to API: {e}")
