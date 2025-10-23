from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from models.cv_model import CVRequest
from services.ai_generator import generate_cv, add_cv, get_all_cvs, get_cv_by_id
import logging

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(title="AI CV Generator API")

# Enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allow all origins for now
    allow_methods=["*"],
    allow_headers=["*"],
)


# ---------- AI CV GENERATION ----------
@app.post("/generate-cv/")
def generate_cv_endpoint(cv_data: CVRequest):
    """
    Generate a CV using AI.
    """
    try:
        generated_cv = generate_cv(cv_data)
        return {"generated_cv": generated_cv}
    except Exception as e:
        logger.error(f"Error generating CV: {e}")
        raise HTTPException(status_code=500, detail=str(e))


# ---------- MANUAL CV CREATION ----------
@app.post("/cv/")
def create_cv(cv_data: dict):
    """
    Add a CV manually (without AI).
    """
    try:
        result = add_cv(cv_data)
        return {"message": "CV added successfully", "cv": result}
    except Exception as e:
        logger.error(f"Error adding CV: {e}")
        raise HTTPException(status_code=500, detail=str(e))


# ---------- GET ALL CVS ----------
@app.get("/cv/all/")
def list_cvs(skip: int = 0, limit: int = 20):
    """
    Get all CVs from MongoDB.
    """
    try:
        cvs = get_all_cvs(skip, limit)
        return {"total": len(cvs), "cvs": cvs}
    except Exception as e:
        logger.error(f"Error fetching CVs: {e}")
        raise HTTPException(status_code=500, detail=str(e))


# ---------- GET SINGLE CV ----------
@app.get("/cv/{cv_id}")
def get_cv_by_id_endpoint(cv_id: str):
    """
    Retrieve a single CV by its ID.
    """
    try:
        cv = get_cv_by_id(cv_id)
        if "error" in cv:
            raise HTTPException(status_code=404, detail=cv["error"])
        return cv
    except Exception as e:
        logger.error(f"Error fetching CV by ID: {e}")
        raise HTTPException(status_code=500, detail=str(e))


# ---------- ROOT ----------
@app.get("/")
def root():
    """
    Root endpoint for testing.
    """
    return {"message": "✅ AI CV Generator backend is running!"}
