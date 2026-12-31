# Day 9 — Document Chunking & Local Embeddings

## Chosen Settings
- **Model:** `sentence-transformers/all-MiniLM-L6-v2` (local Hugging Face embeddings)
- **Chunk size:** `1000` characters
- **Chunk overlap:** `200` characters
- **Why:** Balances context and retrieval precision. Smaller chunks (300) split sentences and lose surrounding meaning, while larger chunks (2000) pack too much unrelated text into a single vector.

## Chunk Size Experiment
| Chunk Size | Overlap | Total Chunks | Cuts Sentences in Half? | Notes |
| --- | --- | --- | --- | --- |
| 300 | 200 | <!-- number --> | Yes / No | High fragmentation |
| 1000 | 200 | <!-- number --> | Yes / No | Chosen default |
| 2000 | 200 | <!-- number --> | Yes / No | Too broad for focused Q&A |

## Similarity Experiment (Cosine Similarity)
**Topic sentences:**
0. LangChain chains connect prompts to LLMs
1. Vector embeddings turn text into numbers
2. RAG retrieves notes before answering

**Unrelated sentences:**
3. Pizza dough needs yeast to rise
4. Monsoon clouds bring heavy rain
5. Cricket bowlers aim for yorkers

| Pair | Type | Score |
| --- | --- | --- |
| 0 vs 1 | Topic–Topic | <!-- e.g. 0.52 --> |
| 0 vs 2 | Topic–Topic | <!-- e.g. 0.48 --> |
| 1 vs 2 | Topic–Topic | <!-- e.g. 0.41 --> |
| 0 vs 3 | Topic–Unrelated | <!-- e.g. 0.05 --> |
| 1 vs 4 | Topic–Unrelated | <!-- e.g. 0.02 --> |
| 2 vs 5 | Topic–Unrelated | <!-- e.g. 0.08 --> |

## Surprising Pair
