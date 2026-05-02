from langchain_openai import ChatOpenAI
from core.config import config

def get_llm(model_name: str = None, temperature: float = 0.7):
    """
    Returns an instance of the LLM. 
    Currently defaults to OpenAI models.
    """
    name = model_name or config.DEFAULT_MODEL
    return ChatOpenAI(
        api_key=config.OPENAI_API_KEY,
        model=name,
        temperature=temperature
    )
