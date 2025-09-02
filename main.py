from fastapi import FastAPI
from pydantic import BaseModel
import pandas as pd
import joblib

# Load trained model
model = joblib.load("fraud_detection_model.pkl")

# Initialize FastAPI
app = FastAPI(title="🕵️ Fraud Transaction Detection API")

# Request schema
class Transaction(BaseModel):
    amount: float
    transaction_type: str
    account_age_days: int
    location: str
    time_of_day: str

# Encoding maps
type_map = {"payment": 0, "transfer": 1, "withdrawal": 2, "deposit": 3}
loc_map = {"USA": 0, "India": 1, "UK": 2, "Germany": 3, "Canada": 4}
time_map = {"morning": 0, "afternoon": 1, "evening": 2, "night": 3}

@app.get("/")
def home():
    return {"message": "Fraud Detection API is running 🚀"}

@app.post("/predict")
def predict(transaction: Transaction):
    # Convert input into dataframe
    input_data = pd.DataFrame([[
        transaction.amount,
        type_map[transaction.transaction_type],
        transaction.account_age_days,
        loc_map[transaction.location],
        time_map[transaction.time_of_day]
    ]], columns=["amount", "transaction_type", "account_age_days", "location", "time_of_day"])

    # Make prediction
    prediction = model.predict(input_data)[0]

    result = "FRAUD" if prediction == 1 else "NOT FRAUD"
    return {"prediction": int(prediction), "result": result}
