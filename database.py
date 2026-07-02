# importing necessary libraries
import sqlite3

# Function to get a database connection
def get_connection():
    conn = sqlite3.connect("health_prediction.db")
    return conn

# Function to create the patients table
def create_table():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS patients (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            full_name TEXT NOT NULL,
            date_of_birth TEXT NOT NULL,
            email TEXT NOT NULL,
            glucose REAL,
            hemoglobin REAL,
            cholesterol REAL,
            remarks TEXT
        )
    """)
    conn.commit()
    conn.close()

# Function to add a new patient to the database
def add_patient(
    full_name,
    date_of_birth,
    email,
    glucose,
    hemoglobin,
    cholesterol,
    remarks
):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO patients (
            full_name,
            date_of_birth,
            email,
            glucose,
            hemoglobin,
            cholesterol,
            remarks
        )
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (
        full_name,
        date_of_birth,
        email,
        glucose,
        hemoglobin,
        cholesterol,
        remarks
    ))
    conn.commit()
    conn.close()

# Function to retrieve all patients from the database
def get_all_patients():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM patients")

    patients = cursor.fetchall()

    conn.close()

    return patients

# Function to retrieve a patient by ID from the database
def get_patient_by_id(patient_id):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM patients WHERE id = ?",
        (patient_id,)
    )

    patient = cursor.fetchone()

    conn.close()

    return patient

# Function to update a patient's information in the database
def update_patient(
    patient_id,
    full_name,
    date_of_birth,
    email,
    glucose,
    hemoglobin,
    cholesterol,
    remarks
):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE patients
        SET
            full_name = ?,
            date_of_birth = ?,
            email = ?,
            glucose = ?,
            hemoglobin = ?,
            cholesterol = ?,
            remarks = ?
        WHERE id = ?
    """, (
        full_name,
        date_of_birth,
        email,
        glucose,
        hemoglobin,
        cholesterol,
        remarks,
        patient_id
    ))

    conn.commit()
    conn.close()

# Function to delete a patient from the database
def delete_patient(patient_id):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM patients WHERE id = ?",
        (patient_id,)
    )

    conn.commit()
    conn.close()

def patient_exists(full_name, date_of_birth, email):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT 1
        FROM patients
        WHERE full_name = ?
        AND date_of_birth = ?
        AND email = ?
    """, (
        full_name,
        date_of_birth,
        email
    ))

    exists = cursor.fetchone() is not None

    conn.close()

    return exists