# Customer Churn Prediction System

## 1. Project Overview

The Customer Churn Prediction System is a machine learning-based web application designed to predict whether a customer is likely to stop using a company's products or services.

The system uses historical customer data and a Logistic Regression algorithm to identify customers who are at risk of leaving. It helps businesses understand customer behaviour, identify potential churn, and develop effective customer retention strategies.

The application is developed using Python and Streamlit, providing a simple and interactive interface for making customer churn predictions.

## 2. Project Objectives

The main objectives of this project are to:

- Predict whether a customer is likely to churn or remain with the company.
- Analyse customer information and service usage.
- Identify customers who are at risk of leaving.
- Calculate the probability of customer churn.
- Help businesses improve customer satisfaction and retention.
- Demonstrate the application of machine learning in business analytics.

## 3. Technologies Used

The following technologies and libraries were used in developing the project:

| Technology | Purpose |
|---|---|
| Python | Programming language |
| Pandas | Data manipulation and analysis |
| NumPy | Numerical computations |
| Scikit-learn | Machine learning |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| Joblib | Model serialization |
| Streamlit | Web application development |
| Plotly | Interactive visualization |

## 4. Machine Learning Algorithm

### Logistic Regression

Logistic Regression was used to develop the customer churn prediction model.

It is a supervised machine learning classification algorithm that predicts the probability of a customer belonging to a particular class.

The model classifies customers into two categories:

- **0 – Not Churned:** Customer is predicted to remain with the company.
- **1 – Churned:** Customer is predicted to leave the company.

## 5. Dataset Description

The project uses customer information containing the following features:

- Customer tenure
- Monthly charges
- Total charges
- Gender
- Senior citizen status
- Partner status
- Dependents
- Phone service
- Multiple lines
- Internet service
- Online security
- Online backup
- Device protection
- Technical support
- Streaming TV
- Streaming movies
- Contract type
- Payment method
- Paperless billing

The target variable is **Churn**, which indicates whether a customer has left the company.

## 6. System Features

The application provides the following functionalities:

1. Customer information input.
2. Customer data processing.
3. Machine learning-based churn prediction.
4. Churn probability calculation.
5. Interactive prediction interface.
6. Display of customer churn results.
7. Customer retention decision support.

## 7. Project Structure

```text
customer-churn-prediction/
│
├── streamlit_app.py
├── logistic_churn_model.pkl
├── requirements.txt
├── churn.csv
└── README.md
```

## 8. Installation and Setup

Follow these steps to run the project locally.

### Step 1: Clone the Repository

```bash
git clone https://github.com/franceschukwuocha/customer-churn-prediction.git
```

### Step 2: Navigate to the Project Directory

```bash
cd customer-churn-prediction
```

### Step 3: Create a Virtual Environment

```bash
python -m venv venv
```

Activate the environment:

**Windows:**

```bash
venv\Scripts\activate
```

**Mac/Linux:**

```bash
source venv/bin/activate
```

### Step 4: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 5: Run the Application

```bash
streamlit run streamlit_app.py
```

The application will open in your web browser.

## 9. How to Use the Application

1. Open the Customer Churn Prediction System.
2. Enter the customer's information.
3. Select the customer's service and payment details.
4. Click the **Predict Customer Churn** button.
5. View the prediction result.
6. Review the churn probability displayed by the system.

## 10. Expected Output

The system produces one of two prediction results:

- **Likely to Churn:** Indicates that the customer has been classified as a potential churner.
- **Not Likely to Churn:** Indicates that the customer has been classified as likely to remain with the company.

The system also displays the predicted churn probability.

## 11. Model Evaluation

The machine learning model can be evaluated using the following performance metrics:

- Accuracy
- Precision
- Recall
- F1-score
- Confusion Matrix
- ROC-AUC Score

Actual evaluation results should be added after testing the trained model.

## 12. Deployment

The application can be deployed using Streamlit Community Cloud.

Deployment steps:

1. Upload the project files to GitHub.
2. Visit https://share.streamlit.io/
3. Sign in using your GitHub account.
4. Select the project repository.
5. Select `streamlit_app.py` as the main application file.
6. Click Deploy.

Ensure that the trained model file `logistic_churn_model.pkl` is available in the repository or accessible through your deployment setup.

## 13. Future Improvements

Future improvements may include:

- Implementing additional machine learning algorithms.
- Comparing model performance.
- Adding customer churn analytics dashboards.
- Improving prediction accuracy.
- Providing customer retention recommendations.
- Adding database integration.
- Implementing customer data upload functionality.

## 14. Conclusion

The Customer Churn Prediction System demonstrates how machine learning can be applied to identify customers who are likely to discontinue a company's services.

By predicting customer churn, businesses can take proactive measures to improve customer satisfaction, strengthen customer relationships, and reduce customer loss.

## 15. Frances Chukwuocha

**Project Title:** Design and Implementation of a Customer Churn Prediction System

**Programming Language:** Python

**Machine Learning Algorithm:** Logistic Regression

**Framework:** Streamlit

**Project Category:** Machine Learning / Data Science

---

*This project was developed for educational and practical application of machine learning in customer relationship management.*