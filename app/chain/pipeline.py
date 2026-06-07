from app.chain.steps import (
    PromptBuilder,
    LLMRunner,
    ResponseParser,
    PromptBuilderInput,
    ResponseParserOutput,
)


def run_pipeline(question: str, stats: dict) -> ResponseParserOutput:
    prompt_builder = PromptBuilder()
    llm_runner = LLMRunner()
    response_parser = ResponseParser(question=question)

    chain = prompt_builder | llm_runner | response_parser

    input_data = PromptBuilderInput(
        question=question,
        stats=stats
    )

    return chain.invoke(input_data)