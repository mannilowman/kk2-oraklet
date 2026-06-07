import os
import logging
from dotenv import load_dotenv

load_dotenv()

MODEL_NAME = "HuggingFaceTB/SmolLM2-135M-Instruct"
MAX_PROMPT_LENGTH = 2000
LLM_TIMEOUT_SECONDS = 30

SYSTEM_PROMPT = """Du är en dataanalytiker som svarar på frågor om dataset. 
Svara alltid på svenska och håll svaret kort och tydligt. 
Basera ditt svar enbart på den statistik du får."""

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)