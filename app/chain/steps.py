from typing import Dict, Any
from pydantic import BaseModel
from app.chain.runnable import Runnable
from app.config import SYSTEM_PROMPT, MODEL_NAME, MAX_PROMPT_LENGTH, logger


class PromptBuilderInput(BaseModel):
    question: str
    stats: Dict[str, Any]


class PromptBuilderOutput(BaseModel):
    prompt: str


class LLMRunnerOutput(BaseModel):
    raw_output: str


class ResponseParserOutput(BaseModel):
    question: str
    answer: str
    model: str


class PromptBuilder(Runnable[PromptBuilderInput, PromptBuilderOutput]):
    
    def invoke(self, input: PromptBuilderInput) -> PromptBuilderOutput:
        logger.info("PromptBuilder invoked")
        
        if not input.stats:
            raise ValueError("Ingen statistik tillgänglig.")

        stats_text = str(input.stats)
        
        prompt = (
            f"{SYSTEM_PROMPT}\n\n"
            f"Statistik om datasetet:\n{stats_text}\n\n"
            f"Användarens fråga: {input.question}\n"
            f"Svar:"
        )

        if len(prompt) > MAX_PROMPT_LENGTH:
            prompt = prompt[:MAX_PROMPT_LENGTH]

        return PromptBuilderOutput(prompt=prompt)


class LLMRunner(Runnable[PromptBuilderOutput, LLMRunnerOutput]):
    
    _pipeline = None

    @classmethod
    def _get_pipeline(cls):
        if cls._pipeline is None:
            from transformers import pipeline
            cls._pipeline = pipeline(
                "text-generation",
                model=MODEL_NAME,
                device_map="cpu"
            )
        return cls._pipeline

    def invoke(self, input: PromptBuilderOutput) -> LLMRunnerOutput:
        logger.info("LLMRunner invoked")
        
        generator = self._get_pipeline()
        result = generator(
            input.prompt,
            max_new_tokens=200,
            do_sample=False
        )
        
        raw_text = result[0]["generated_text"]
        return LLMRunnerOutput(raw_output=raw_text)


class ResponseParser(Runnable[LLMRunnerOutput, ResponseParserOutput]):
    
    def __init__(self, question: str = ""):
        self.question = question

    def invoke(self, input: LLMRunnerOutput) -> ResponseParserOutput:
        logger.info("ResponseParser invoked")
        
        raw = input.raw_output.strip()
        
        if "Svar:" in raw:
            answer = raw.split("Svar:", 1)[-1].strip()
        else:
            answer = raw
        
        return ResponseParserOutput(
            question=self.question,
            answer=answer,
            model=MODEL_NAME
        )