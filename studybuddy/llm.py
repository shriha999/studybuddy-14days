from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()


def get_llm(model: str = "openai/gpt-oss-120b", temperature: float = 0.7) -> ChatGroq:
    return ChatGroq(model=model, temperature=temperature)