# importing necessary libraries
import streamlit as st
import pandas as pd
from datetime import date
from remarks_prediction import predict_health

from database import (
    create_table,
    add_patient,
    get_all_patients,
    get_patient_by_id,
    update_patient,
    delete_patient,
    patient_exists
)

# Page Configuration
st.set_page_config(
    page_title="Health Prediction Application",
    page_icon="🏥",
    layout="wide"
)

# Adding small CSS styles for better UI
st.markdown("""
<style>

.stApp {
    background: linear-gradient(
        135deg,
        #0f172a,
        #1e293b,
        #334155
    );
}

</style>
""", unsafe_allow_html=True)

st.markdown("""
<style>

h1, h2, h3, label, p {
    color: white !important;
}

</style>
""", unsafe_allow_html=True)

st.markdown("""
<style>

div[data-testid="stVerticalBlockBorderWrapper"] {
    background: rgba(255,255,255,0.03);
    border: 1px solid rgba(255,255,255,0.15);
    border-radius: 15px;
    padding: 20px;
}

</style>
""", unsafe_allow_html=True)

# Create Database Table
create_table()

# Title
st.title("🏥 Health Prediction Application")

st.divider()

# Sidebar view
st.sidebar.title("🏥 Health App")

menu = st.sidebar.radio(
    "Choose an option",
    ["Add Patient", "View Patients"]
)

# ADD PATIENT PAGE
if menu == "Add Patient":

    st.subheader("➕ Add Patient Data")

    with st.container(border=True):

        col1, col2 = st.columns(2)

        with col1:
            full_name = st.text_input("Name")
            email = st.text_input("Email Address")
            glucose = st.number_input(
                "Glucose",
                min_value=0.0
            )

        with col2:
            dob = st.date_input(
            "Date of Birth",
            value=date(1950, 1, 1),
            max_value=date.today()
            )

            hemoglobin = st.number_input(
                "Hemoglobin",
                min_value=0.0
            )
            cholesterol = st.number_input(
                "Cholesterol",
                min_value=0.0
            )


        # validation and saving patient data
        if st.button("Save Patient"):
            if full_name.strip() == "":
                st.error("Name is required.")

            elif not full_name.replace(" ", "").isalpha():
                st.error("Name should contain only letters.")

            elif "@" not in email or "." not in email:
                st.error("Please enter a valid email address.")

            else:
                dob_str = dob.strftime("%Y-%m-%d")
                if patient_exists(full_name, dob_str, email):
                    st.warning("⚠️ Patient already exists!")
                else:
                    with st.spinner("Generating health prediction..."):
                        remarks = predict_health(
                                glucose,
                                hemoglobin,
                                cholesterol
                                )
                    st.write("Generated Remark:", remarks)
                
                    add_patient(
                        full_name,
                        dob_str,
                        email,
                        glucose,
                        hemoglobin,
                        cholesterol,
                        remarks
                    )

                    st.success("✅ Patient added successfully!")

# VIEW PAGE PLACEHOLDER
elif menu == "View Patients":

    st.subheader("📋 View Patients")

    patients = get_all_patients()

    if patients:

        # Display table FIRST
        df = pd.DataFrame(
            patients,
            columns=[
                "ID",
                "Full Name",
                "Date of Birth",
                "Email",
                "Glucose",
                "Hemoglobin",
                "Cholesterol",
                "Remarks"
            ]
        )

        # Adding a statistics card for the total patient count in view page
        st.metric(
        label="Total Patients",
        value=len(df)
            )

        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True
        )

        st.divider()

        # Select patient by id
        patient_ids = df["ID"].tolist()

        selected_id = st.selectbox(
            "Select Patient ID",
            patient_ids
        )

        patient = get_patient_by_id(selected_id)

        patient_id = patient[0]
        full_name = patient[1]
        dob = patient[2]
        email = patient[3]
        glucose = patient[4]
        hemoglobin = patient[5]
        cholesterol = patient[6]
        remarks = patient[7]

        st.subheader("✏️ Update Patient")

        updated_name = st.text_input(
            "Full Name",
            value=full_name
        )

        updated_email = st.text_input(
            "Email",
            value=email
        )

        updated_glucose = st.number_input(
            "Glucose",
            value=float(glucose)
        )

        updated_hemoglobin = st.number_input(
            "Hemoglobin",
            value=float(hemoglobin)
        )

        updated_cholesterol = st.number_input(
            "Cholesterol",
            value=float(cholesterol)
        )

        col1, col2 = st.columns(2)

        with col1:
            update_clicked = st.button(
                "Update Patient",
                use_container_width=True
             )

        with col2:
            delete_clicked = st.button(
                "🗑️ Delete Patient",
                use_container_width=True
        )

        if update_clicked:
            with st.spinner("Updating health assessment..."):

                updated_remarks = predict_health(
                    updated_glucose,
                    updated_hemoglobin,
                    updated_cholesterol
                )

                update_patient(
                    patient_id,
                    updated_name,
                    dob,
                    updated_email,
                    updated_glucose,
                    updated_hemoglobin,
                    updated_cholesterol,
                    updated_remarks
                )

            st.success("Patient updated successfully!")
            st.rerun()

        if delete_clicked:
            delete_patient(patient_id)

            st.success("Patient deleted successfully!")

            st.rerun()
        

else:
    st.warning("No patient records found.")
    
    

