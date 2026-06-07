from fastapi import FastAPI, UploadFile, File, HTTPException
import pandas as pd
import io

from app.schemas import UploadResponse, StatsResponse, AskRequest, AIResponse
from app.data import data_service
from app.chain.pipeline import run_pipeline
from app.config import logger

app = FastAPI()


@app.get("/health")
def health_check():
    return {"status": "ok"}


@app.post("/data/upload", response_model=UploadResponse)
async def upload_data(file: UploadFile = File(...)):
    if not file.filename.endswith(".csv"):
        raise HTTPException(status_code=400, detail="Endast CSV-filer stöds.")

    contents = await file.read()
    
    try:
        df = pd.read_csv(io.BytesIO(contents))
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Kunde inte läsa filen: {str(e)}")

    data_service.set_dataset(df)
    logger.info(f"Dataset uppladdat: {df.shape[0]} rader, {df.shape[1]} kolumner")

    return UploadResponse(
        rows=df.shape[0],
        columns=list(df.columns),
        dtypes={col: str(dtype) for col, dtype in df.dtypes.items()}
    )


@app.get("/data/stats", response_model=StatsResponse)
def get_stats():
    if data_service.df is None:
        raise HTTPException(status_code=404, detail="Inget dataset uppladdat.")

    stats = data_service.get_stats()
    return StatsResponse(stats=stats)


@app.post("/ai/ask", response_model=AIResponse)
def ask_question(request: AskRequest):
    if data_service.df is None:
        raise HTTPException(status_code=400, detail="Ladda upp ett dataset först.")

    if not request.question.strip():
        raise HTTPException(status_code=400, detail="Frågan får inte vara tom.")

    stats = data_service.get_stats()
    
    try:
        result = run_pipeline(
            question=request.question,
            stats=stats
        )
    except Exception as e:
        logger.error(f"Pipeline error: {str(e)}")
        raise HTTPException(status_code=500, detail=f"AI-fel: {str(e)}")

    return AIResponse(
        question=result.question,
        answer=result.answer,
        model=result.model
    )