# KK2 – Oraklet

Ett REST-API som analyserar CSV-dataset med pandas och svarar på naturliga frågor om datan med hjälp av SmolLLM.

## Installation

1. Klona repot:
git clone https://github.com/mannilowman/kk2-oraklet.git
cd kk2-oraklet

2. Skapa virtuell miljö och aktivera:
python -m venv venv
venv\Scripts\activate

3. Installera beroenden:
pip install fastapi uvicorn pandas python-multipart pydantic transformers torch python-dotenv pytest httpx

## Starta servern
uvicorn app.main:app --reload

## Endpoints

### GET /health
Kontrollerar att servern är igång.
Svar: {"status": "ok"}

### POST /data/upload
Ladda upp en CSV-fil för analys.
Svar: antal rader, kolumner och datatyper.

### GET /data/stats
Hämtar beskrivande statistik om det uppladdade datasetet.

### POST /ai/ask
Ställ en fråga om datasetet på svenska.
Exempel: {"question": "Vilken kolumn har högst medelvärde?"}
Svar: {"question": "...", "answer": "...", "model": "HuggingFaceTB/SmolLM2-135M-Instruct"}

## Kör tester
python -m pytest app/tests/ -v

## Antaganden
- Modellen körs lokalt på CPU
- Dataset sparas temporärt i minnet
- Endast CSV-filer stöds
