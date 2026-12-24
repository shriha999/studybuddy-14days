import time
from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()

prompts = [
    "Explain the difference between a chatbot and an AI agent in 2 sentences.",
    "Give 3 bullet points on why chunk size matters in RAG.",
    "Write a 4-line Python helper that reads an env var with a default.",
]

candidates = [
    ("groq-large", ChatGroq(model="openai/gpt-oss-120b", temperature=0)),
    ("groq-small", ChatGroq(model="openai/gpt-oss-20b", temperature=0)),
]

for i, prompt in enumerate(prompts, start=1):
    print(f"\n--- Prompt {i} ---")
    for label, llm in candidates:
        start = time.perf_counter()
        try:
            resp = llm.invoke(prompt)
            elapsed = time.perf_counter() - start
            text = resp.content.strip().replace("\n", " ")
            print(f"{label} ({elapsed:.2f}s): {text[:180]}")
        except Exception as exc:
            print(f"{label} ERROR: {exc}")