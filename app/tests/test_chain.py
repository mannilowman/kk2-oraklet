from unittest.mock import patch
from app.chain.steps import (
    PromptBuilder,
    PromptBuilderInput,
    LLMRunner,
    LLMRunnerOutput,
    ResponseParser,
)


def test_prompt_builder():
    builder = PromptBuilder()
    input_data = PromptBuilderInput(
        question="Vad är medelvärdet?",
        stats={"alder": {"mean": 27.5, "min": 25.0, "max": 30.0}}
    )
    result = builder.invoke(input_data)
    assert "Vad är medelvärdet?" in result.prompt
    assert "27.5" in result.prompt


def test_prompt_builder_empty_stats():
    builder = PromptBuilder()
    input_data = PromptBuilderInput(
        question="Vad är medelvärdet?",
        stats={}
    )
    try:
        builder.invoke(input_data)
        assert False, "Skulle ha kastat ValueError"
    except ValueError:
        pass


def test_response_parser():
    parser = ResponseParser(question="Vad är medelvärdet?")
    input_data = LLMRunnerOutput(
        raw_output="Statistik om datasetet:\n\nSvar: Medelvärdet är 27.5."
    )
    result = parser.invoke(input_data)
    assert result.question == "Vad är medelvärdet?"
    assert "27.5" in result.answer


def test_llm_runner_mocked():
    with patch.object(LLMRunner, "_get_pipeline") as mock_pipeline:
        mock_pipeline.return_value = lambda prompt, **kwargs: [
            {"generated_text": f"{prompt}\nSvar: Mockat svar."}
        ]
        runner = LLMRunner()
        from app.chain.steps import PromptBuilderOutput
        result = runner.invoke(PromptBuilderOutput(prompt="Test prompt"))
        assert "Mockat svar" in result.raw_output


def test_full_chain_mocked():
    with patch.object(LLMRunner, "_get_pipeline") as mock_pipeline:
        mock_pipeline.return_value = lambda prompt, **kwargs: [
            {"generated_text": f"{prompt}\nSvar: Medelvärdet är 27.5."}
        ]
        from app.chain.pipeline import run_pipeline
        result = run_pipeline(
            question="Vad är medelvärdet?",
            stats={"alder": {"mean": 27.5}}
        )
        assert result.question == "Vad är medelvärdet?"
        assert result.answer is not None