
import streamlit as st
import pandas as pd
import sqlite3
import joblib
import uuid
from pathlib import Path
from datetime import datetime

# =====================================================
# 1. PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="Loan Application Portal",
    page_icon="🏦",
    layout="wide",
    initial_sidebar_state="collapsed"
)

BASE_DIR = Path(__file__).resolve().parent
MODEL_FILE = BASE_DIR / "loan_model.pkl"
DATABASE_FILE = BASE_DIR / "applications.db"

# =====================================================
# 2. PROFESSIONAL DESIGN
# =====================================================

st.markdown("""
<style>
.stApp {
    background-color: #f4f7fb;
}

header {
    background: transparent !important;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1250px;
}

.brand-box {
    background: linear-gradient(110deg, #102b50, #174c75);
    padding: 30px;
    border-radius: 14px;
    color: white;
    margin-bottom: 25px;
}

.brand-kicker {
    color: #a9d8e8;
    font-size: 13px;
    font-weight: 600;
    letter-spacing: 2px;
}

.brand-title {
    color: white;
    font-size: 34px;
    font-weight: 700;
    margin-top: 8px;
}

.brand-subtitle {
    color: #e0eaf2;
    font-size: 15px;
    margin-top: 8px;
}

div[data-testid="stMetric"] {
    background: white;
    padding: 18px;
    border: 1px solid #e3eaf1;
    border-radius: 12px;
}

.stButton button,
.stDownloadButton button {
    border-radius: 8px;
    font-weight: 600;
}

.section-heading {
    color: #163b60;
    font-size: 20px;
    font-weight: 700;
    margin-top: 10px;
}
</style>
""", unsafe_allow_html=True)

# =====================================================
# 3. LOAD AI MODEL
# =====================================================

@st.cache_resource
def load_model():
    if not MODEL_FILE.exists():
        return None

    return joblib.load(MODEL_FILE)

model = load_model()

# =====================================================
# 4. DATABASE FUNCTIONS
# =====================================================

def get_connection():
    return sqlite3.connect(DATABASE_FILE)

def create_database():
    with get_connection() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS loan_applications (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                application_id TEXT UNIQUE NOT NULL,
                applicant_name TEXT,
                email TEXT,
                phone TEXT,
                age INTEGER,
                loan_purpose TEXT,
                loan_amount REAL,
                status TEXT,
                confidence REAL,
                applicant_data TEXT,
                created_at TEXT
            )
        """)
        conn.commit()

def save_application(
    application_id,
    applicant_name,
    email,
    phone,
    age,
    loan_purpose,
    loan_amount,
    status,
    confidence,
    applicant_data
):
    with get_connection() as conn:
        conn.execute("""
            INSERT INTO loan_applications (
                application_id,
                applicant_name,
                email,
                phone,
                age,
                loan_purpose,
                loan_amount,
                status,
                confidence,
                applicant_data,
                created_at
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            application_id,
            applicant_name,
            email,
            phone,
            age,
            loan_purpose,
            loan_amount,
            status,
            confidence,
            applicant_data,
            datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        ))
        conn.commit()

def get_application(application_id):
    with get_connection() as conn:
        return pd.read_sql_query(
            """
            SELECT * FROM loan_applications
            WHERE application_id = ?
            """,
            conn,
            params=(application_id,)
        )

def get_all_applications():
    with get_connection() as conn:
        return pd.read_sql_query(
            """
            SELECT * FROM loan_applications
            ORDER BY id DESC
            """,
            conn
        )

create_database()

# =====================================================
# 5. SESSION STATE
# =====================================================

if "application_result" not in st.session_state:
    st.session_state.application_result = None

# =====================================================
# 6. APPLICATION HEADER
# =====================================================

st.markdown("""
<div class="brand-box">
    <div class="brand-kicker">
        DIGITAL LENDING • APPLICATION SERVICES
    </div>
    <div class="brand-title">
        Loan Application Portal
    </div>
    <div class="brand-subtitle">
        A streamlined application experience with
        AI-assisted assessment and application tracking.
    </div>
</div>
""", unsafe_allow_html=True)

# =====================================================
# 7. NAVIGATION
# =====================================================

tab1, tab2, tab3 = st.tabs([
    "Loan Application",
    "Track Application",
    "Management Dashboard"
])

# =====================================================
# 8. LOAN APPLICATION
# =====================================================

with tab1:

    st.markdown(
        '<div class="section-heading">Applicant Information</div>',
        unsafe_allow_html=True
    )

    with st.form("loan_application_form"):

        col1, col2 = st.columns(2)

        with col1:
            applicant_name = st.text_input(
                "Full Name",
                placeholder="Enter your full name"
            )

            email = st.text_input(
                "Email Address",
                placeholder="example@email.com"
            )

            phone = st.text_input(
                "Mobile Number",
                placeholder="Enter mobile number"
            )

            age = st.number_input(
                "Age",
                min_value=18,
                max_value=100,
                value=25
            )

            gender = st.selectbox(
                "Gender",
                ["Male", "Female"]
            )

            married = st.selectbox(
                "Marital Status",
                ["Yes", "No"]
            )

            dependents = st.selectbox(
                "Number of Dependents",
                ["0", "1", "2", "3+"]
            )

        with col2:
            education = st.selectbox(
                "Education",
                ["Graduate", "Not Graduate"]
            )

            self_employed = st.selectbox(
                "Self Employed",
                ["No", "Yes"]
            )

            applicant_income = st.number_input(
                "Applicant Monthly Income (₹)",
                min_value=0,
                value=30000,
                step=1000
            )

            coapplicant_income = st.number_input(
                "Co-applicant Monthly Income (₹)",
                min_value=0,
                value=0,
                step=1000
            )

            loan_amount = st.number_input(
                "Loan Amount (₹)",
                min_value=1000,
                value=100000,
                step=5000
            )

            loan_term = st.selectbox(
                "Loan Term (Months)",
                [120, 180, 240, 300, 360, 420, 480]
            )

            credit_history = st.selectbox(
                "Credit History",
                ["Good", "Poor"]
            )

            property_area = st.selectbox(
                "Property Area",
                ["Urban", "Semiurban", "Rural"]
            )

        loan_purpose = st.selectbox(
            "Loan Purpose",
            [
                "Home Loan",
                "Personal Loan",
                "Education Loan",
                "Business Loan",
                "Vehicle Loan",
                "Other"
            ]
        )

        st.divider()

        agree = st.checkbox(
            "I confirm that the information provided is correct."
        )

        submitted = st.form_submit_button(
            "Submit Loan Application",
            use_container_width=True,
            type="primary"
        )

    # =================================================
    # 9. AI PREDICTION AND APPLICATION SUBMISSION
    # =================================================

    if submitted:

        if not applicant_name.strip():
            st.error("Please enter your full name.")

        elif not email.strip() or "@" not in email:
            st.error("Please enter a valid email address.")

        elif not phone.strip() or not phone.isdigit() or len(phone) != 10:
            st.error("Please enter a valid 10-digit mobile number.")

        elif applicant_income <= 0:
            st.error("Applicant income must be greater than zero.")

        elif loan_amount <= 0:
            st.error("Loan amount must be greater than zero.")

        elif not agree:
            st.error("Please confirm your application details.")

        elif model is None:
            st.error(
                "AI model not found. Please make sure "
                "loan_model.pkl is inside your project folder."
            )

        else:
            try:
                input_data = pd.DataFrame([{
                    "Gender": gender,
                    "Married": married,
                    "Dependents": dependents,
                    "Education": education,
                    "Self_Employed": self_employed,
                    "ApplicantIncome": applicant_income,
                    "CoapplicantIncome": coapplicant_income,
                    "LoanAmount": loan_amount / 1000,
                    "Loan_Amount_Term": loan_term,
                    "Credit_History": 1 if credit_history == "Good" else 0,
                    "Property_Area": property_area
                }])

                prediction = model.predict(input_data)[0]

                if str(prediction).strip().upper() in ["Y", "1", "TRUE", "APPROVED"]:
                    status = "Approved"
                else:
                    status = "Rejected"

                confidence = None

                if hasattr(model, "predict_proba"):
                    probabilities = model.predict_proba(input_data)[0]
                    confidence = float(max(probabilities)) * 100

                application_id = (
                    "LAP-" + uuid.uuid4().hex[:8].upper()
                )

                applicant_data = input_data.to_json(
                    orient="records"
                )

                save_application(
                    application_id,
                    applicant_name.strip(),
                    email.strip(),
                    phone.strip(),
                    int(age),
                    loan_purpose,
                    float(loan_amount),
                    status,
                    confidence,
                    applicant_data
                )

                st.session_state.application_result = {
                    "application_id": application_id,
                    "status": status,
                    "confidence": confidence,
                    "name": applicant_name.strip()
                }

                st.success(
                    "Your application has been submitted successfully!"
                )

            except Exception as error:
                st.error(
                    f"Application processing error: {error}"
                )

    # =================================================
    # 10. APPLICATION REFERENCE CARD
    # =================================================

    result = st.session_state.application_result

    if result is not None:

        st.divider()

        st.subheader("Application Submission Details")

        with st.container(border=True):

            st.caption("APPLICATION REFERENCE")

            st.title(result["application_id"])

            st.write(
                "Applicant:",
                result["name"]
            )

            if result["status"] == "Approved":
                st.success("AI Prediction: Approved")
            else:
                st.error("AI Prediction: Rejected")

            if result["confidence"] is not None:
                st.metric(
                    "Model Confidence",
                    f'{result["confidence"]:.2f}%'
                )

            st.info(
                "Keep this reference ID to track your application."
            )

            st.code(result["application_id"])

# =====================================================
# 11. TRACK APPLICATION
# =====================================================

with tab2:

    st.subheader("Track Your Loan Application")

    st.write(
        "Enter your application reference ID to check your application details."
    )

    with st.form("tracking_form"):

        tracking_id = st.text_input(
            "Application Reference ID",
            placeholder="Example: LAP-A1B2C3D4"
        )

        track_button = st.form_submit_button(
            "Track Application",
            use_container_width=True
        )

    if track_button:

        if tracking_id.strip():

            record = get_application(
                tracking_id.strip().upper()
            )

            if not record.empty:

                data = record.iloc[0]

                st.success("Application found!")

                col1, col2 = st.columns(2)

                with col1:
                    st.metric(
                        "Application ID",
                        data["application_id"]
                    )

                    st.metric(
                        "Applicant Name",
                        data["applicant_name"]
                    )

                    st.metric(
                        "Loan Amount",
                        f'₹{data["loan_amount"]:,.2f}'
                    )

                with col2:
                    st.metric(
                        "Application Status",
                        data["status"]
                    )

                    st.metric(
                        "Loan Purpose",
                        data["loan_purpose"]
                    )

                    st.metric(
                        "Submitted On",
                        data["created_at"]
                    )

                if pd.notna(data["confidence"]):
                    st.metric(
                        "Model Confidence",
                        f'{data["confidence"]:.2f}%'
                    )

            else:
                st.warning(
                    "No application found. Please check your reference ID."
                )

        else:
            st.error("Please enter an application ID.")

# =====================================================
# 12. MANAGEMENT DASHBOARD
# =====================================================

with tab3:

    st.subheader("Management Dashboard")

    applications = get_all_applications()

    if applications.empty:

        st.info("No applications have been submitted yet.")

    else:

        total = len(applications)

        approved = len(
            applications[applications["status"] == "Approved"]
        )

        rejected = len(
            applications[applications["status"] == "Rejected"]
        )

        approval_rate = (
            approved / total * 100
            if total > 0 else 0
        )

        col1, col2, col3, col4 = st.columns(4)

        col1.metric("Total Applications", total)
        col2.metric("Approved", approved)
        col3.metric("Rejected", rejected)
        col4.metric("Approval Rate", f"{approval_rate:.1f}%")

        st.divider()

        st.subheader("Application Records")

        display_data = applications.drop(
            columns=["applicant_data"],
            errors="ignore"
        )

        st.dataframe(
            display_data,
            use_container_width=True,
            hide_index=True
        )

        st.subheader("Application Analysis")

        chart_col1, chart_col2 = st.columns(2)

        with chart_col1:
            st.write("Application Status")
            status_counts = applications["status"].value_counts()
            st.bar_chart(status_counts)

        with chart_col2:
            st.write("Loan Purpose")
            purpose_counts = applications["loan_purpose"].value_counts()
            st.bar_chart(purpose_counts)

        csv_data = applications.to_csv(index=False).encode("utf-8")

        st.download_button(
            label="Download Application Report (CSV)",
            data=csv_data,
            file_name="loan_application_report.csv",
            mime="text/csv",
            use_container_width=True
        )

# =====================================================
# 13. FOOTER
# =====================================================

st.divider()

st.caption(
    "AI-Based Loan Approval Prediction System | "
    "Academic Project Prototype"
)

st.caption(
    "This system provides educational predictions only. "
    "Predictions are not actual bank lending decisions."
)