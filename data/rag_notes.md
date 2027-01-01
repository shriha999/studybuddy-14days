# RAG & Vector Stores Notes
Large language models are pretrained on broad text corpora and fine-tuned for instruction following.
Vector stores index embeddings so semantic search retrieves passages by meaning rather than exact keywords.
Chunking with overlap preserves context across boundaries, and persisting ChromaDB in chroma_db avoids re-embedding.
MMR balances relevance and diversity across retrieved chunks.
