# 🏥 Health Prediction Application

## Overview

The Health Prediction Application is a web-based healthcare management system developed using Python and Streamlit.

The application allows users to manage patient records, perform CRUD operations, validate patient information, store records in a SQLite database, and generate AI-powered health predictions using Google's Gemini API.

## Features

### Patient Management

* Add Patient
* View Patient Records
* Update Patient Information
* Delete Patient Records

### Data Validation

* Name validation
* Email validation
* Date of Birth validation
* Numeric validation for health metrics

### AI Health Assessment

* Integration with Google Gemini API
* Generates health-related remarks based on:

  * Glucose
  * Hemoglobin
  * Cholesterol

### Persistent Storage

* SQLite database for storing patient records

---

## Technology Stack

### Frontend

* Streamlit

### Backend

* Python

### Database

* SQLite

### AI Integration

* Google Gemini API

---

## Project Structure

health_prediction_app/

├── app.py

├── database.py

├── remarks_prediction.py

├── requirements.txt

├── README.md

└── .gitignore

---

## Installation

### Clone Repository

git clone <repository-url>

cd health_prediction_app

### Create Virtual Environment

python -m venv venv

### Activate Virtual Environment

Windows:

venv\Scripts\activate

### Install Dependencies

pip install -r requirements.txt

---

## Configure Gemini API Key

Create a `.env` file in the project root directory:

GEMINI_API_KEY=YOUR_API_KEY

---

## Run Application

streamlit run app.py

---

## AI Prediction Workflow

1. User enters patient information.
2. Health metrics are sent to the Gemini API.
3. Gemini generates a health assessment.
4. The generated remark is stored in the database.
5. When a patient record is updated, the health assessment is regenerated.

---

## Challenges Faced

* Gemini API integration and model configuration
* Secure API key management using `.env`
* Handling API quota limitations
* Synchronizing health remarks during updates
* Designing a user-friendly Streamlit interface

---

## Author

Detty Stanly

Junior AI/ML Developer Assessment Project