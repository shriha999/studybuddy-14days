# Day 10 — Vector Stores and Retrievers

## Setup
- Vector store: Chroma (`langchain-chroma`) persisted to `./chroma_db`
- Embeddings: `sentence-transformers/all-MiniLM-L6-v2`
- Collection: `studybuddy`
- Guard: `if not store.get(limit=1)["ids"]:` so documents are only indexed once
- Added `chroma_db/` to `.gitignore`
- Sample corpus: `data/rag_notes.md`

## 5-Question Retrieval Check
| # | Question | Source & Page | Right Chunk? (Yes/No) |
|---|----------|---------------|-----------------------|
| 1 | How are LLMs trained and what data do they use? | `data\rag_notes.md`, page `N/A` | Yes |
| 2 | What is a vector store and how does semantic search work? | `data\rag_notes.md`, page `N/A` | Yes |
| 3 | Why is document chunking important before creating embeddings? | `data\rag_notes.md`, page `N/A` | Yes |
| 4 | What is the difference between similarity search and MMR retrieval? | `data\rag_notes.md`, page `N/A` | Yes |
| 5 | How does persisting a vector database help avoid re-embedding? | `data\rag_notes.md`, page `N/A` | Yes |

**Score:** `5/5` right passages.

## Comparison: `k=2` vs `k=6` vs MMR
- **`k=2`:** More focused, less noise, but can miss supporting context if the answer spans multiple chunks.
- **`k=6`:** Higher recall and more context, though on a small single-file note it repeats the same passage.
- **MMR (`k=4`):** Balances relevance and diversity, reducing duplicate or near-identical chunks on larger multi-page documents.
-
