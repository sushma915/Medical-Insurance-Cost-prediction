import streamlit as st
import pandas as pd
import joblib

# Load Model
model = joblib.load("medical_insurance_cost.pkl")

# ------------------------------
# Feature Engineering Functions
# ------------------------------

def bmi_category(bmi):
    if bmi < 18.5:
        return "Underweight"
    elif bmi < 25:
        return "Normal"
    elif bmi < 30:
        return "Overweight"
    else:
        return "Obese"

def age_group(age):
    if age <= 30:
        return "Young"
    elif age <= 45:
        return "Adult"
    elif age <= 60:
        return "Middle Age"
    else:
        return "Senior"

# ------------------------------
# UI
# ------------------------------

st.set_page_config(page_title="Medical Insurance Cost Prediction")

st.title("🏥 Medical Insurance Cost Prediction")

st.write("Enter the patient details below.")

age = st.number_input("Age", min_value=18, max_value=100, value=25)

sex = st.selectbox(
    "Gender",
    ["male", "female"]
)

bmi = st.number_input(
    "BMI",
    min_value=10.0,
    max_value=60.0,
    value=25.0,
    step=0.1
)

children = st.number_input(
    "Children",
    min_value=0,
    max_value=10,
    value=0
)

smoker = st.selectbox(
    "Smoker",
    ["yes", "no"]
)

region = st.selectbox(
    "Region",
    [
        "northeast",
        "northwest",
        "southeast",
        "southwest"
    ]
)

# ------------------------------
# Prediction
# ------------------------------

if st.button("Predict Medical Cost"):

    family_size = children + 1

    bmi_age = bmi * age

    bmi_cat = bmi_category(bmi)

    age_grp = age_group(age)

    input_data = pd.DataFrame({
        "age":[age],
        "sex":[sex],
        "bmi":[bmi],
        "children":[children],
        "smoker":[smoker],
        "region":[region],
        "family size":[family_size],
        "Bmi category":[bmi_cat],
        "age group":[age_grp],
        "bmi age":[bmi_age]
    })

    prediction = model.predict(input_data)

    st.success(f"Estimated Medical Insurance Cost: ${prediction[0]:,.2f}")