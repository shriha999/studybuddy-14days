# Day 4 — Prompt Templates & First Chain

- **Workflow vs. Agent:** In a workflow you define the fixed steps in code, whereas in an agent the model decides which steps and tools to take.

## Batch Output (`college` level)
### Embeddings
- **What they are:** Dense, low-dimensional vectors that map items (words, sentences, images, etc.) so that semantically similar items lie close together, compressing high-dim, sparse raw data.
- **How they're obtained:** Train a neural model (e.g., Word2Vec/GloVe, CNN, Transformer, GNN) on a task; the hidden-layer weights or intermediate activations become the embeddings.
- **Why they matter:** Vector distance encodes similarity, arithmetic can capture analogies, and the compact representations enable fast search, recommendation, clustering, transfer learning, and downstream classification.

### Tokens
- **Token:** smallest meaningful unit; stores a **type** and its **lexeme** (the actual text).
- **Lexical analysis:** first compiler phase that scans characters, groups them into tokens, and skips whitespace/comments.
- **Token categories:** keywords, identifiers, literals, operators, separators — used by the parser to build syntax trees.

### Temperature
- Temperature reflects the average kinetic energy of particles; higher values mean faster, more energetic motion.
- Main scales: °C (0 °C = freezing, 100 °C = boiling), K (absolute), K = °C + 273.15), °F (primarily U.S.).
- Thermometers translate particle-energy changes into readings; heat spontaneously flows from higher- to lower-temperature regions until equilibrium.
-- Temperature reflects the average kinetic energy of particles; higher values mean faster, more energetic motion.
- Main scales: °C (0 °C = freezing, 100 °C = boiling), K (absolute), K = °C + 273.15), °F (primarily U.S.).
- Thermometers translate particle-energy changes into readings; heat spontaneously flows from higher- to lower-temperature regions until equilibrium.
-
-