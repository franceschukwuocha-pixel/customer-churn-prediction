import joblib
import pandas as pd
import streamlit as st
import os

# page configuration

st.set_page_config(
    page_title="Churn Prediction App",
    page_icon=":bar_chart:",
    layout="wide",
)

st.title("Customer Churn Prediction System")
st.write(
    "Enter the customer details below to predict whether the customer "
    "is likely to churn or not."
)

# Load the trained model
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

MODEL_PATH = os.path.join(BASE_DIR, "logistic_Churn_Model.pkl")

if not os.path.exists(MODEL_PATH):
   st.error(
        "The trained model file 'logistic_Churn_Model.pkl' is missing. "
        "Please ensure the model logistic_Churn_Model.pkl" "is available in your project folder." 

    )
   st.stop()

model = joblib.load(MODEL_PATH)

st.success("The trained model has been loaded successfully.")

# Input fields for customer details
st.header("Customer Details")

col1, col2, col3 = st.columns(3)

with col1:
 tenure = st.number_input(
    "Tenure (in months)", min_value=0, max_value=100, value=12
)
monthly_charges = st.number_input(
    "Monthly Charges", min_value=0.0, max_value=1000.0, value=70.0
)
total_charges = st.number_input(
    "Total Charges", min_value=0.0, max_value=10000.0, value=1000.0
)
gender = st.selectbox("Gender", options=["Male", "Female"])
senior_citizen = st.selectbox("Senior Citizen", options=["Yes", "No"])
partner = st.selectbox("Partner", options=["Yes", "No"])

dependents = st.selectbox("Dependents", options=["Yes", "No"])
phone_service = st.selectbox("Phone Service", options=["Yes", "No"])
multiple_lines = st.selectbox("Multiple Lines", options=["Yes", "No", "No phone service"])
internet_service = st.selectbox(
    "Internet Service", options=["DSL", "Fiber optic", "No"]
)
with col2:
   online_security = st.selectbox(
        "Online Security", options=["Yes", "No", "No internet service"]
    )
   online_backup = st.selectbox(
        "Online Backup", options=["Yes", "No", "No internet service"]
    )
   device_protection = st.selectbox(
        "Device Protection", options=["Yes", "No", "No internet service"]
    )
   tech_support = st.selectbox(
        "Tech Support", options=["Yes", "No", "No internet service"]
    )
   streaming_tv = st.selectbox(
        "Streaming TV", options=["Yes", "No", "No internet service"]
    )
   streaming_movies = st.selectbox(
        "Streaming Movies", options=["Yes", "No", "No internet service"]
    )
contract = st.selectbox(
    "Contract",
    options=["Month-to-month", "One year", "Two year"],
)
payment_method = st.selectbox(
    "Payment Method",
    options=[
        "Electronic check",
        "Mailed check",
        "Bank transfer (automatic)",
        "Credit card (automatic)",
    ],
)
paperless_billing = st.selectbox("Paperless Billing", options=["Yes", "No"])

# Prediction

if st.button("Predict Customer Churn"):
    # This pipeline was trained on these three features only.
    input_data = pd.DataFrame(
        {
            "tenure": [tenure],
            "MonthlyCharges": [monthly_charges],
            "Contract": [contract],
        }
    )

    prediction = model.predict(input_data)
    prediction_proba = model.predict_proba(input_data)

    # Support models trained with either 0/1 or No/Yes class labels.
    classes = list(model.classes_)
    if 1 in classes:
        churn_class = 1
    elif "Yes" in classes:
        churn_class = "Yes"
    else:
        st.error("The trained model does not contain a recognizable churn class.")
        st.stop()

    churn_class_index = classes.index(churn_class)
    churn_probability = prediction_proba[0][churn_class_index]

    st.subheader("Prediction Result")

    if prediction[0] == churn_class:
        st.error(
            f"⚠️ The customer is likely to churn. "
            f"Probability: {churn_probability:.2%}"
        )
    else:
        st.success(
            f"✅ The customer is not likely to churn. "
            f"Probability: {churn_probability:.2%}"
        )

    st.write(f"Churn Probability: {churn_probability:.2%}")
    st.progress(
        float(churn_probability),
        text=f"Churn Probability: {churn_probability:.2%}",
    )
