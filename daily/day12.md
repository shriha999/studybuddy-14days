# Day 12 — Intro to n8n Workflows

## Overview
Built and ran a 4-node workflow in **n8n Cloud** (`n8n/day12-intro-workflow.json`) that fetches the Wikipedia summary for **Retrieval-augmented generation**, keeps only the `title` field, and generates 3 StudyBuddy bullet points using a Basic LLM Chain.

## Workflow Pipeline
1. **Manual Trigger** — starts the workflow on demand.
2. **HTTP Request** — `GET https://en.wikipedia.org/api/rest_v1/page/summary/Retrieval-augmented_generation`
3. **Edit Fields (Set)** — keeps only `title` (`{{ $json.title }}`).
4. **Basic LLM Chain** — turns the topic title into 3 StudyBuddy bullet points.

## Key Concepts
* **Triggers:** Events that kick off a run (here, a manual click rather than a webhook or schedule).
* **Nodes:** Individual steps in the pipeline that fetch, transform, or reason over data.
* **JSON items:** Structured records passed between nodes (for example, `{"title": "Retrieval-augmented generation"}`).
* **Expressions:** Dynamic references like `{{ $json.title }}` that pull values from upstream data instead of hardcoding text.

## Sample Output (Execution 5)
* RAG retrieves relevant information from external sources before generating an answer.
* The model uses the retrieved information as context, without needing to retrain.
* RAG can improve factual accuracy, but irrelevant or outdated sources can still lead to errors.

## Python Chains vs. n8n
Python chains give finer programmatic control inside `app.py` / `.venv`, while visual n8n workflows make inspecting data flow between API calls and LLM steps faster.
