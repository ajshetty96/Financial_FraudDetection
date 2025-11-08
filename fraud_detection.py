import streamlit as st
import pandas as pd
import joblib

# ----------------------------------------
# 1. Model Loading
# ----------------------------------------
MODEL_PATH = 'fraud_detection_pipeline.pickle'

try:
    # Load the trained model pipeline [34:04]
    model = joblib.load(MODEL_PATH)
except FileNotFoundError:
    st.error(f"Model file not found at: {MODEL_PATH}. Please run the analysis script first to create it.")
    st.stop() # Stop the app if the model isn't found

# ----------------------------------------
# 2. Streamlit UI and Input Handling
# ----------------------------------------
st.title("Fraud Detection Prediction App")
st.markdown("Please enter the transaction details and use the **Predict** button.")
st.divider()

# Input Fields
# Select box for categorical feature 'type' [34:57]
transaction_type = st.selectbox(
    "Transaction Type",
    ('PAYMENT', 'TRANSFER', 'CASH_OUT', 'CASH_IN', 'DEBIT')
)

# Number inputs for numerical features
amount = st.number_input("Amount", min_value=0.0, value=1000.0, step=100.0)

st.subheader("Sender Account (Old and New Balance)")
old_balance_original = st.number_input("Old Balance (Sender)", min_value=0.0, value=10000.0, step=100.0)
new_balance_original = st.number_input("New Balance (Sender)", min_value=0.0, value=9000.0, step=100.0)

st.subheader("Receiver Account (Old and New Balance)")
old_balance_destination = st.number_input("Old Balance (Receiver)", min_value=0.0, value=0.0, step=100.0)
new_balance_destination = st.number_input("New Balance (Receiver)", min_value=0.0, value=0.0, step=100.0)

# ----------------------------------------
# 3. Prediction Logic
# ----------------------------------------
if st.button("Predict"):
    # Create a DataFrame with input data [37:34]
    input_data = pd.DataFrame([{
        'type': transaction_type,
        'amount': amount,
        'oldbalanceOrg': old_balance_original,
        'newbalanceOrig': new_balance_original,
        'oldbalanceDest': old_balance_destination,
        'newbalanceDest': new_balance_destination
        # Only the 6 features used by the preprocessor are included
    }])
    
    # Make prediction [38:35]
    prediction = model.predict(input_data)[0]

    # Display results [39:19]
    st.subheader(f"Prediction: {int(prediction)}")
    
    if prediction == 1:
        st.error("🚨 This transaction can be **FRAUD**.")
    else:
        st.success("✅ This transaction looks like it is **NOT a fraud**.")

st.markdown("---")
st.caption("A prediction of '1' means Fraud, and '0' means Not Fraud.")

# To run the app, save this file as 'fraud_detection.py' and run 
# `streamlit run fraud_detection.py` in your terminal.