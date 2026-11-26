# 🏦 AI-Based Loan Approval Prediction System

## 📌 Project Overview

The **AI-Based Loan Approval Prediction System** is a machine learning web application designed to predict whether a loan application may be approved or rejected based on applicant details.

The system uses Logistic Regression to analyze financial and personal information and provides an easy-to-use interface built with Streamlit.

## 🎯 Objectives

- Automate preliminary loan approval prediction.
- Analyze applicant financial information.
- Reduce manual effort in preliminary assessment.
- Generate unique application reference IDs.
- Allow applicants to track their applications.
- Provide an administrative dashboard to view application records.

## ⚙️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming Language |
| Streamlit | Web Application Interface |
| Pandas | Data Processing |
| Scikit-learn | Machine Learning |
| Logistic Regression | Prediction Algorithm |
| SQLite | Database Management |
| Joblib | Model Serialization |

## 🤖 Machine Learning Model

- Algorithm: Logistic Regression
- Dataset: Loan Approval Dataset
- Dataset Size: 614 records
- Input Features: 11
- Target Variable: Loan Status (Approved/Rejected)
- Recorded Model Accuracy: Approximately 86.18%

## ✨ Key Features

1. **Loan Application:** Collects applicant personal and financial details.
2. **AI Prediction:** Predicts loan approval or rejection.
3. **Application Reference ID:** Generates a unique application ID.
4. **Application Tracking:** Allows users to check application details.
5. **Management Dashboard:** Displays application statistics and records.
6. **CSV Export:** Allows downloading application records.

## 🔄 Project Workflow

1. Collect the loan dataset.
2. Preprocess the dataset.
3. Train the Logistic Regression model.
4. Save the trained model using Joblib.
5. Collect applicant information through Streamlit.
6. Generate an AI-based prediction.
7. Store application details in SQLite.
8. Display the result and generate a reference ID.

## 📂 Project Structure

```text
AI-Loan-Prediction/
│
├── app.py
├── train.py
├── dataset.csv
├── loan_model.pkl
├── requirements.txt
├── README.md
└── .gitignore
```

## 💻 Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/prajwalgowdajdev/AI-Loan-Prediction.git
```

### 2. Open the project folder

```bash
cd AI-Loan-Prediction
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the application

```bash
python -m streamlit run app.py
```

The application will open in your browser.

## 📊 Expected Results

The application provides:

- Approved or rejected predictions.
- Unique application reference IDs.
- Application tracking.
- Management dashboard.
- Application records and CSV reports.

## 🚀 Future Enhancements

- Integration with larger loan datasets.
- Comparison of multiple machine learning algorithms.
- Secure user authentication.
- Document verification.
- Improved model explainability.
- Cloud deployment.

## 👨‍💻 Project Team

| Name | USN |
|---|---|
| Kushal Kumar GS | 24BBTCA066 |
| Prajwal Gowda J | 24BBTCA087 |
| S Chandrashekar | 24BBTCA100 |

**Department:** Computer Science and Engineering (AI & ML)  
**University:** CMR University, Bengaluru  
**Semester:** V

## ⚠️ Disclaimer

This project is developed for academic and educational purposes. Predictions are preliminary machine learning outputs and do not represent actual bank lending decisions.

## 📚 References

- Python Documentation
- Streamlit Documentation
- Pandas Documentation
- Scikit-learn Documentation
- SQLite Documentation
