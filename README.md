# 🕵️‍♂️ Fraud Transaction Detection

## 📌 Project Overview

This project demonstrates how to detect fraudulent transactions using **Machine Learning**.
A synthetic dataset of financial transactions is generated and a **Random Forest Classifier** is trained to classify transactions as either **Fraud (1)** or **Not Fraud (0)**.

## 📂 Dataset

The dataset (`fraud_transactions.csv`) contains the following columns:

* `transaction_id` → Unique ID of the transaction
* `amount` → Transaction amount
* `transaction_type` → Type of transaction (payment, transfer, withdrawal, deposit)
* `account_age_days` → Age of the account in days
* `location` → Transaction location (USA, India, UK, Germany, Canada)
* `time_of_day` → Transaction time (morning, afternoon, evening, night)
* `is_fraud` → Target variable (0 = Not Fraud, 1 = Fraud)

## ⚙️ Installation

Clone the repo and install dependencies:

```bash
git clone https://github.com/your-username/fraud-detection.git
cd fraud-detection
uv pip install -r requirements.txt
```

### requirements.txt

```
numpy
pandas
scikit-learn
matplotlib
seaborn
```

*(Add `tensorflow==2.15.0` if you want to try a deep learning model)*

## 🚀 Usage

Run the model training script:

```bash
python fraud_detection.py
```

It will:

* Preprocess data (encode categorical features)
* Train a Random Forest classifier
* Print classification report & accuracy
* Show confusion matrix heatmap

## 📊 Results

* **Target Variable:** `is_fraud`
* **Accuracy:** \~95–97% (varies with random seed)
* **Confusion Matrix Example:**

|                      | Predicted Not Fraud | Predicted Fraud |
| -------------------- | ------------------- | --------------- |
| **Actual Not Fraud** | 178                 | 2               |
| **Actual Fraud**     | 5                   | 15              |

## 🌟 Future Work

* Implement **Deep Learning** (TensorFlow/Keras)
* Try **SMOTE** to handle fraud class imbalance
* Deploy as a **REST API** for real-time fraud detection

---

