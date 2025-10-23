from pydantic import BaseModel
from typing import List

class CVRequest(BaseModel):
    full_name: str
    job_title: str
    skills: List[str]
    experience: str
    education: str
