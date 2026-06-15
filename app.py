import streamlit as st
import sqlite3
import pandas as pd
import re
from datetime import date
from model import predict_health

# -----------------------------
# PAGE CONFIG
# -----------------------------
st.set_page_config(
    page_title="AI Health Prediction System",
    page_icon="🏥",
    layout="wide"
)

# -----------------------------
# DATABASE CONNECTION
# -----------------------------
conn = sqlite3.connect(
    "patients.db",
    check_same_thread=False
)
cursor = conn.cursor()

# -----------------------------
# SIDEBAR
# -----------------------------
st.sidebar.title("🏥 Health Dashboard")

st.sidebar.info("""
AI Health Prediction System

Features:
✔ CRUD Operations
✔ Machine Learning
✔ SQLite Database
✔ Data Validation
✔ Interactive Dashboard
""")

# -----------------------------
# TITLE
# -----------------------------
st.title("🏥 AI Health Prediction System")

st.markdown(
    "Predict patient health risk using Machine Learning"
)

st.divider()

# -----------------------------
# ADD RECORD
# -----------------------------
st.header("➕ Add Patient Record")

col1, col2 = st.columns(2)

with col1:

    name = st.text_input(
        "👤 Full Name"
    )

    email = st.text_input(
        "📧 Email Address"
    )

    dob = st.date_input(
        "📅 Date of Birth"
    )

with col2:

    glucose = st.number_input(
        "🩸 Glucose",
        min_value=0.0
    )

    cholesterol = st.number_input(
        "🫀 Cholesterol",
        min_value=0.0
    )

    haemoglobin = st.number_input(
        "🧪 Haemoglobin",
        min_value=0.0
    )

if st.button("🚀 Predict & Save"):

    if name.strip() == "":
        st.error(
            "Please enter your name"
        )

    elif not re.match(
        r"[^@]+@[^@]+\.[^@]+",
        email
    ):
        st.error(
            "Please enter a valid email address"
        )

    elif dob > date.today():
        st.error(
            "Date of Birth cannot be in future"
        )

    else:

        prediction = predict_health(
            glucose,
            cholesterol,
            haemoglobin
        )

        cursor.execute("""
        INSERT INTO patients
        (
            name,
            email,
            dob,
            glucose,
            cholesterol,
            haemoglobin,
            prediction
        )
        VALUES (?, ?, ?, ?, ?, ?, ?)
        """,
        (
            name,
            email,
            str(dob),
            glucose,
            cholesterol,
            haemoglobin,
            prediction
        ))

        conn.commit()

        st.success(
            "✅ Record Saved Successfully!"
        )

        if prediction == "High Health Risk":

            st.error(
                "⚠️ Prediction: High Health Risk"
            )

        else:

            st.success(
                "✅ Prediction: Healthy"
            )

st.divider()

# -----------------------------
# VIEW RECORDS
# -----------------------------
st.header("📋 Patient Records")

records = cursor.execute(
    "SELECT * FROM patients"
).fetchall()

df = pd.DataFrame(
    records,
    columns=[
        "ID",
        "Name",
        "Email",
        "DOB",
        "Glucose",
        "Cholesterol",
        "Haemoglobin",
        "Prediction"
    ]
)

st.metric(
    label="👥 Total Patients",
    value=len(df)
)

st.dataframe(
    df,
    use_container_width=True
)

st.divider()

# -----------------------------
# UPDATE RECORD
# -----------------------------
st.header("✏️ Update Patient Record")

update_id = st.number_input(
    "Patient ID",
    min_value=1,
    step=1,
    key="update"
)

new_name = st.text_input(
    "New Name"
)

new_email = st.text_input(
    "New Email"
)

if st.button("Update Record"):

    if new_name.strip() == "":
        st.error(
            "Please enter new name"
        )

    elif not re.match(
        r"[^@]+@[^@]+\.[^@]+",
        new_email
    ):
        st.error(
            "Please enter valid email"
        )

    else:

        cursor.execute(
            """
            UPDATE patients
            SET name=?,
                email=?
            WHERE id=?
            """,
            (
                new_name,
                new_email,
                update_id
            )
        )

        conn.commit()

        st.success(
            "✅ Record Updated Successfully!"
        )

st.divider()

# -----------------------------
# DELETE RECORD
# -----------------------------
st.header("🗑️ Delete Patient Record")

delete_id = st.number_input(
    "Enter Patient ID to Delete",
    min_value=1,
    step=1,
    key="delete"
)

if st.button("Delete Record"):

    cursor.execute(
        "DELETE FROM patients WHERE id=?",
        (delete_id,)
    )

    conn.commit()

    st.success(
        "✅ Record Deleted Successfully!"
    )