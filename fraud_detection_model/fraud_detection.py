import streamlit as st 
import pandas as pd 
import joblib 

model = joblib.load("fraud_detection_model.pkl")

st.title("Fraud Detection Prediction App by Telvin")
st.sidebar.image("Streamlit image.png", use_column_width= True)

st.markdown("Input the transaction details below and click predict")

st.divider()

transaction_type = st.selectbox("Transaction Type", ["PAYMENT","TRANSFER","CASH_OUT","DEPOSIT"])
amount = st.number_input("Amount",min_value = 0.0, value= 1000.0)
oldbalanceOrg = st.number_input("Old balance (Sender)", min_value = 0.0, value = 1000.0)
newbalanceOrg = st.number_input("New Balance (Sender)", min_value = 0.0, value= 9000.0)
oldbalanceDest = st.number_input("Old Balance (Receiver)", min_value = 0.0, value= 0.0)
newbalanceDest = st.number_input("New Balance (Receiver)", min_value = 0.0, value = 0.0)


if st.button("Predict"):
    input_data = pd.DataFrame([{
        "type": transaction_type,
        "amount": amount,
        "oldbalanceOrg": oldbalanceOrg,
        "newbalanceOrig": newbalanceOrg,
        "oldbalanceDest": oldbalanceDest,
        "newbalanceDest": newbalanceDest
    }])[["type", "amount", "oldbalanceOrg", "newbalanceOrig", "oldbalanceDest", "newbalanceDest"]]
    
    prediction = model.predict(input_data)[0]
    
    st.subheader(f"Prediction : '{int(prediction)}'")
    
    st.write("Input columns:", input_data.columns.tolist())
    
    if prediction == 1:
        st.error("Suspicious transaction identified.")
    else:
        st.success("No signs of fraud detected.")
