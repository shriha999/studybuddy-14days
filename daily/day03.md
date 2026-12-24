# Day 3 — Open and Closed Models

## Setup Notes
- Provider switching lives in `llm.py` (`get_llm()` reads `LLM_PROVIDER` from `.env`).
- Local Ollama was skipped on this laptop, so Day 3 compares two Groq cloud models (`openai/gpt-oss-120b` and `openai/gpt-oss-20b`).

## Comparison Table

| Prompt | Model | Time (s) | Quality (1-5) | Notes |
| --- | --- | --- | --- | --- |
| P1 (chatbot vs AI agent) | `openai/gpt-oss-120b` (Groq) | | | |
| P1 (chatbot vs AI agent) | `openai/gpt-oss-20b` (Groq) | | | |
| P2 (RAG chunk size) | `openai/gpt-oss-120b` (Groq) | | | |
| P2 (RAG chunk size) | `openai/gpt-oss-20b` (Groq) | | | |
| P3 (env var helper) | `openai/gpt-oss-120b` (Groq) | 0.67 | | Clean typed helper with docstring |
| P3 (env var helper) | `openai/gpt-oss-20b` (Groq) | 0.72 | | Clean typed helper with docstring |

## Choice for StudyBuddy
- **Selected model:** `openai/gpt-oss-120b` (with `openai/gpt-oss-20b` as a fast fallback)
- **Why:** Both finished in under a second on code generation, so picking based on accuracy/reasoning for study explanations makes sense.
-