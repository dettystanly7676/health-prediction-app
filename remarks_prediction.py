# importing necessary libraries
import google.generativeai as genai
from dotenv import load_dotenv
import os

# Load environment variables from .env file
load_dotenv()

# Configure the Gemini API key
api_key = os.getenv("GEMINI_API_KEY")

genai.configure(api_key=api_key)

# Initialize the Gemini Generative Model
model = genai.GenerativeModel("gemini-flash-latest")

# Fallback prediction if the Gemini API request fails.
def predict_health(glucose, hemoglobin, cholesterol):

    try:
        prompt = f"""
        You are a medical expert. Analyze the following patient values:

        Glucose: {glucose}
        Hemoglobin: {hemoglobin}
        Cholesterol: {cholesterol}

        Give one line health assessment based on the values provided.
        """

        response = model.generate_content(prompt)

        return response.text.strip()
    except Exception as e:
        # Fallback prediction if the Gemini API key quota is exceeded.
        risks = []

        if glucose > 180:
            risks.append("High Diabetes Risk")

        if cholesterol > 240:
            risks.append("High Cholesterol Risk")

        if hemoglobin < 12:
            risks.append("Possible Anemia")

        if not risks:
            return "Normal"

        return ", ".join(risks)