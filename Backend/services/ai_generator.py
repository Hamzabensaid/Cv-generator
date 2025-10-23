import os
from dotenv import load_dotenv
from huggingface_hub import InferenceClient
from pymongo import MongoClient
from bson import ObjectId
from datetime import datetime

# Load environment variables
load_dotenv()

HF_TOKEN = os.getenv("HF_TOKEN")
if not HF_TOKEN:
    raise ValueError("❌ HF_TOKEN not found in environment variables.")

# Initialize Hugging Face client
client = InferenceClient(provider="groq", api_key=HF_TOKEN)

# MongoDB setup
MONGO_URI = os.getenv("MONGO_URI", "mongodb://localhost:27017/")
DB_NAME = os.getenv("DB_NAME", "cv_management")
COLLECTION_NAME = "cvs"

mongo_client = MongoClient(MONGO_URI)
db = mongo_client[DB_NAME]
collection = db[COLLECTION_NAME]


# ---------- AI CV GENERATION ----------

def generate_cv(data):
    """
    Generate a professional CV using Hugging Face InferenceClient.
    """
    prompt = f"""
You are an expert CV writer. Generate a professional, well-formatted CV in English.

Name: {data.full_name}
Job Title: {data.job_title}
Skills: {', '.join(data.skills)}
Experience: {data.experience}
Education: {data.education}

Include these sections:
- Professional Summary
- Skills
- Work Experience
- Education
"""

    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[{"role": "user", "content": prompt}],
    )

    ai_generated_text = response.choices[0].message.content.strip()

    # Save to MongoDB
    cv_data = {
        "full_name": data.full_name,
        "job_title": data.job_title,
        "skills": data.skills,
        "experience": data.experience,
        "education": data.education,
        "generated_text": ai_generated_text,
        "created_at": datetime.utcnow(),
    }

    result = collection.insert_one(cv_data)
    cv_data["_id"] = str(result.inserted_id)

    return cv_data


# ---------- MANUAL CRUD OPERATIONS ----------

def add_cv(cv_data: dict):
    """
    Add a new CV manually (without AI generation).
    """
    cv_data["created_at"] = datetime.utcnow()
    result = collection.insert_one(cv_data)
    cv_data["_id"] = str(result.inserted_id)
    return cv_data


def get_all_cvs(skip: int = 0, limit: int = 20):
    """
    Retrieve all CVs from the database.
    """
    cvs = list(collection.find().skip(skip).limit(limit))
    for cv in cvs:
        cv["_id"] = str(cv["_id"])
    return cvs


def get_cv_by_id(cv_id: str):
    """
    Retrieve a single CV by its ID.
    """
    cv = collection.find_one({"_id": ObjectId(cv_id)})
    if not cv:
        return {"error": "CV not found."}
    cv["_id"] = str(cv["_id"])
    return cv
