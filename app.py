import streamlit as st
import pandas as pd
import joblib


model = joblib.load("fraud_detection_model.pkl")


st.title("🕵️ Fraud Transaction Detection App")

st.markdown("""
This app predicts whether a transaction is **Fraudulent (1)** or **Not Fraud (0)**  
using a trained **Random Forest Classifier**.
""")

# Sidebar inputs
st.sidebar.header("Enter Transaction Details")


amount = st.sidebar.number_input("Transaction Amount ($)", min_value=0.0, max_value=10000.0, step=10.0)
transaction_type = st.sidebar.selectbox("Transaction Type", ["payment", "transfer", "withdrawal", "deposit"])
account_age_days = st.sidebar.slider("Account Age (days)", 0, 5000, 365)
location = st.sidebar.selectbox("Location", ["USA", "India", "UK", "Germany", "Canada"])
time_of_day = st.sidebar.selectbox("Time of Day", ["morning", "afternoon", "evening", "night"])

# Encode categorical features manually (same as LabelEncoder)
type_map = {"payment":0, "transfer":1, "withdrawal":2, "deposit":3}
loc_map = {"USA":0, "India":1, "UK":2, "Germany":3, "Canada":4}
time_map = {"morning":0, "afternoon":1, "evening":2, "night":3}



input_data = pd.DataFrame([[
    amount,
    type_map[transaction_type],
    account_age_days,
    loc_map[location],
    time_map[time_of_day]
]], columns=["amount", "transaction_type", "account_age_days", "location", "time_of_day"])



# Prediction
if st.sidebar.button("Predict Fraud?"):
    prediction = model.predict(input_data)[0]
    if prediction == 1:
        st.error("⚠️ This transaction is predicted as **FRAUD**")
    else:
        st.success("✅ This transaction is predicted as **NOT FRAUD**")

