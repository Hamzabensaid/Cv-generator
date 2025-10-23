from fastapi import APIRouter, HTTPException
from services.ai_generator import generate_cv, add_cv, get_all_cvs, get_cv_by_id

router = APIRouter(prefix="/api/v1/cv", tags=["CVs"])

@router.post("/generate")
def ai_generate_cv(data: dict):
    return generate_cv(data)

@router.post("/")
def create_cv(data: dict):
    return add_cv(data)

@router.get("/")
def list_cvs(skip: int = 0, limit: int = 20):
    return get_all_cvs(skip, limit)

@router.get("/{cv_id}")
def get_cv(cv_id: str):
    result = get_cv_by_id(cv_id)
    if "error" in result:
        raise HTTPException(status_code=404, detail=result["error"])
    return result
