from langchain_ollama import ChatOllama


def get_llm(model: str = "llama3.2", temperature: float = 0):
    """
    Return a local Ollama LLM instance.

    Args:
        model: Ollama model name (default: llama3.2)
        temperature: Sampling temperature (0 = deterministic)

    Returns:
        ChatOllama instance ready for LangChain agents.
    """
    return ChatOllama(
        model=model,
        temperature=temperature,
    )