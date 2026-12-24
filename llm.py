import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_ollama import ChatOllama

load_dotenv()


def get_llm(model: str | None = None, temperature: float = 0.0):
    provider = os.getenv("LLM_PROVIDER", "groq").strip().lower()

    if provider == "groq":
        selected_model = model or os.getenv("GROQ_MODEL", "openai/gpt-oss-120b")
        return ChatGroq(model=selected_model, temperature=temperature)

    if provider == "ollama":
        selected_model = model or os.getenv("OLLAMA_MODEL", "llama3.2")
        return ChatOllama(model=selected_model, temperature=temperature)

    raise ValueError(f"Unsupported LLM_PROVIDER: {provider}. Use 'groq' or 'ollama'.")