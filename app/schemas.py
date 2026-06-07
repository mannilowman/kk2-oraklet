from pydantic import BaseModel
from typing import List, Dict, Any

class UploadResponse(BaseModel):
    rows: int
    columns: List[str]
    dtypes: Dict[str, str]

class StatsResponse(BaseModel):
    stats: Dict[str, Any]

class AskRequest(BaseModel):
    question: str

class AIResponse(BaseModel):
    question: str
    answer: str
    model: str