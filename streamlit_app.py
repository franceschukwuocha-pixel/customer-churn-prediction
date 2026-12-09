import streamlit as st
import pandas as pd
import joblib

model = joblib.load('logistic_churn_model.pkl')

st.set_page_config(page_title="Churn Prediction App", page_icon=":bar_chart:", layout="wide")

st.title("Customer Churn Prediction System")

st.write("Enter the customer details below to predict whether the customer is likely to churn or not.")
#Customer Details Input
st.header("Customer Details")

tenure = st.number_input("Tenure (in months)", min_value=0, max_value=100, value=12)

monthly_charges = st.number_input("Monthly Charges", min_value=0.0, max_value=1000.0, value=70.0)

total_charges = st.number_input("Total Charges", min_value=0.0, max_value=10000.0, value=500.0)

gender = st.selectbox("Gender", options=["Male", "Female"]) ; gender = 1 if gender == "Male" else 0

senior_citizen = st.selectbox("Senior Citizen", options=["Yes", "No"])

partner = st.selectbox("Has Partner", options=["Yes", "No"])

dependents = st.selectbox("Has Dependents", options=["Yes", "No"])

phone_service = st.selectbox("Phone Service", options=["Yes", "No"])

multiple_lines = st.selectbox("Multiple Lines", options=["Yes", "No", "No phone service"])

internet_service = st.selectbox("Internet Service", options=["DSL", "Fiber optic", "No"])
online_security = st.selectbox("Online Security", options=["Yes", "No", "No internet service"])
online_backup = st.selectbox("Online Backup", options=["Yes", "No", "No internet service"])
device_protection = st.selectbox("Device Protection", options=["Yes", "No", "No internet service"])
tech_support = st.selectbox("Tech Support", options=["Yes", "No", "No internet service"])
streaming_tv = st.selectbox("Streaming TV", options=["Yes", "No", "No internet service"])
streaming_movies = st.selectbox("Streaming Movies", options=["Yes", "No", "No internet service"])
contract = st.selectbox("Contract", options=["Month-to-month", "One year", "Two year"])
payment_method = st.selectbox("Payment Method", options=["Electronic check", "Mailed check", "Bank transfer (automatic)", "Credit card (automatic)"])
paperless_billing = st.selectbox("Paperless Billing", options=["Yes", "No"])
#Prediction Button
if st.button("Predict Customer Churn"):

    # Prepare the input data for prediction
    input_data = pd.DataFrame({
        'tenure': [tenure],
        'MonthlyCharges': [monthly_charges],
        'TotalCharges': [total_charges],
        'gender': [gender],
        'SeniorCitizen': [1 if senior_citizen == "Yes" else 0],
        'Partner': [1 if partner == "Yes" else 0],
        'Dependents': [1 if dependents == "Yes" else 0],
        'PhoneService': [1 if phone_service == "Yes" else 0],
        'MultipleLines': [multiple_lines],
        'InternetService': [internet_service],
        'OnlineSecurity': [online_security],
        'OnlineBackup': [online_backup],
        'DeviceProtection': [device_protection],
        'TechSupport': [tech_support],
        'StreamingTV': [streaming_tv],
        'StreamingMovies': [streaming_movies],
        'Contract': [contract],
        'PaymentMethod': [payment_method],
        'PaperlessBilling': [1 if paperless_billing == "Yes" else 0]
    })

    # Make prediction
    prediction = model.predict(input_data)
    prediction_proba = model.predict_proba(input_data)

    # Display the result
    if prediction[0] == 1:
        st.error(f"The customer is likely to churn. (Probability: {prediction_proba[0][1]:.2f})")
    else:
        st.success(f"The customer is not likely to churn. (Probability: {prediction_proba[0][0]:.2f})")