# frontend/services/cv_service.py
import requests
from dataclasses import asdict

BASE_URL = "http://localhost:8000"  # Update if your backend URL changes

def generate_cv(cv_data):
    """
    Send CV data to backend to generate a CV.

    cv_data: can be either a dict or a dataclass instance with keys:
             full_name, job_title, skills, experience, education
    """
    try:
        # Convert dataclass to dict if necessary
        if hasattr(cv_data, "__dataclass_fields__"):
            payload = asdict(cv_data)
        else:
            payload = cv_data

        response = requests.post(f"{BASE_URL}/generate-cv/", json=payload)
        response.raise_for_status()
        return response.json().get("generated_cv", "")
    except requests.RequestException as e:
        print(f"Error generating CV: {e}")
        return None

def add_cv(cv_data):
    """
    Store a CV in backend (if you implement storage endpoint in backend)
    """
    try:
        response = requests.post(f"{BASE_URL}/add-cv/", json=cv_data)
        response.raise_for_status()
        return response.json()
    except requests.RequestException as e:
        print(f"Error adding CV: {e}")
        return None

def get_all_cvs():
    """
    Retrieve all CVs from backend.
    """
    try:
        response = requests.get(f"{BASE_URL}/cvs/")
        response.raise_for_status()
        return response.json()
    except requests.RequestException as e:
        print(f"Error fetching CVs: {e}")
        return []

def get_cv_by_id(cv_id):
    """
    Retrieve a specific CV by its ID from backend.
    """
    try:
        response = requests.get(f"{BASE_URL}/cv/{cv_id}")
        response.raise_for_status()
        return response.json()
    except requests.RequestException as e:
        print(f"Error fetching CV by ID: {e}")
        return None
