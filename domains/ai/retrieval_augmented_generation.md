# Retrieval-Augmented Generation (RAG) — Comprehensive Guide

> **Role Summary**: RAG engineers design and maintain systems that combine information retrieval with generative AI, enabling LLMs to answer questions grounded in private or up-to-date knowledge bases rather than relying solely on training data.

---

## 📋 Table of Contents

- [What Is RAG?](#what-is-rag)
- [Core Architecture](#core-architecture)
- [Indexing Pipeline](#indexing-pipeline)
  - [Document Ingestion](#1-document-ingestion)
  - [Chunking Strategies](#2-chunking-strategies)
  - [Embedding Models](#3-embedding-models)
  - [Vector Databases](#4-vector-databases)
- [Retrieval Methods](#retrieval-methods)
- [Generation Phase](#generation-phase)
- [Advanced RAG Patterns](#advanced-rag-patterns)
- [Evaluation](#evaluation)
- [Tooling & Stacks](#tooling--stacks)
- [TPM Perspective](#tpm-perspective)
- [Key Papers & Resources](#key-papers--resources)

---

## What Is RAG?

**Retrieval-Augmented Generation (RAG)** is a technique that supplements an LLM's parametric knowledge (baked-in during training) with dynamically retrieved external documents at inference time.

### Why RAG Instead of Fine-Tuning?

| Dimension | RAG | Fine-Tuning |
| :--- | :--- | :--- |
| **Data freshness** | ✅ Always up-to-date (re-index anytime) | ❌ Stale; requires re-training |
| **Data transparency** | ✅ Retrieve → inspect → cite sources | ❌ Knowledge is opaque |
| **Cost** | ✅ No GPU training cost | ❌ Expensive training runs |
| **Iteration speed** | ✅ Hours to update the knowledge base | ❌ Days/weeks to re-train |
| **Hallucination risk** | ✅ Lower (grounded in retrieved text) | ❌ Higher on knowledge-intensive tasks |
| **Latency** | ⚠️ Added retrieval step | ✅ Single forward pass |
| **Deep skill learning** | ❌ Cannot learn new capabilities | ✅ Can internalize new patterns |

**Rule of thumb**: Use RAG when the problem is about *knowledge access*. Use fine-tuning when the problem is about *behavior or style*.

---

## Core Architecture

```
                    ┌─────────────────── INDEXING (Offline) ───────────────────┐
                    │                                                           │
  Raw Documents ──► │ Load → Clean → Chunk → Embed → Store in Vector DB        │
                    │                                                           │
                    └───────────────────────────────────────────────────────────┘

                    ┌─────────────────── RETRIEVAL + GENERATION (Online) ──────┐
                    │                                                           │
  User Query ─────► │ Embed Query → Search Vector DB → Retrieve Top-K Chunks   │
                    │                    │                                      │
                    │                    ▼                                      │
                    │        Augmented Prompt:                                  │
                    │        [System] + [Context Chunks] + [User Query]         │
                    │                    │                                      │
                    │                    ▼                                      │
                    │              LLM Generation                               │
                    │                    │                                      │
                    │                    ▼                                      │
                    │              Cited Response                               │
                    └───────────────────────────────────────────────────────────┘
```

---

## Indexing Pipeline

### 1. Document Ingestion

**Supported formats**: PDF, DOCX, HTML, Markdown, CSV, JSON, PPTX, email, Confluence/Notion exports

**Key challenges**:
- PDF parsing fidelity (tables, multi-column layouts, scanned images)
- Handling document metadata (author, date, source URL, access level)
- Incremental indexing (only re-index changed documents)

**Tools**: `pypdf`, `pdfplumber`, `unstructured.io`, `docling` (IBM)

---

### 2. Chunking Strategies

Chunking determines how documents are split before embedding. This is one of the highest-leverage decisions in RAG.

| Strategy | Description | Best For |
| :--- | :--- | :--- |
| **Fixed-size** | Split by character count (e.g., 512 chars, 50 char overlap) | Simple, fast; good baseline |
| **Sentence-based** | Split at sentence boundaries using NLP | Preserves semantic units |
| **Paragraph-based** | Split at double newlines | Narrative documents |
| **Semantic** | Split when topic shifts (embedding similarity drops) | Long, topic-varied documents |
| **Hierarchical** | Preserve parent–child relationships (doc → section → paragraph) | Structured documents |
| **Agentic / Late chunking** | Embed full doc, then chunk embeddings | Long-context models |

**Chunk size guidance**:
- Too small → insufficient context per chunk → poor answers
- Too large → irrelevant context dilutes the signal → poor answers
- Start at **512–1024 tokens** with **10–20% overlap**; tune empirically

---

### 3. Embedding Models

An **embedding model** converts text into a dense vector that captures semantic meaning. Similar texts have similar vectors.

| Model | Dimensions | Notes |
| :--- | :--- | :--- |
| `text-embedding-3-small` (OpenAI) | 1,536 | Great quality, low cost |
| `text-embedding-3-large` (OpenAI) | 3,072 | Best OpenAI quality |
| `gemini-embedding-004` (Google) | 3,072 | State-of-the-art as of 2025 |
| `voyage-3` (Anthropic) | 1,024 | Excellent for RAG |
| `bge-large-en-v1.5` (BAAI) | 1,024 | Best open-source |
| `e5-mistral-7b` (Mistral) | 4,096 | Strong instruction-following |

**Evaluate on**: [MTEB Leaderboard](https://huggingface.co/spaces/mteb/leaderboard)

---

### 4. Vector Databases

| Database | Hosting | Highlights |
| :--- | :--- | :--- |
| **Pinecone** | Managed cloud | Easiest to start; good at scale |
| **Weaviate** | Cloud + self-hosted | Hybrid search built-in; GraphQL API |
| **Qdrant** | Cloud + self-hosted | Rust-based; very fast; payload filtering |
| **Chroma** | Self-hosted (local dev) | Best for prototyping |
| **pgvector** | PostgreSQL extension | Keep vectors in existing Postgres DB |
| **Milvus** | Self-hosted / cloud | High-scale enterprise; complex setup |
| **Redis Vector** | Managed Redis | Good for low-latency, small datasets |

**Key features to evaluate**: ANN algorithm (HNSW, IVF), filtering on metadata, batch upsert speed, multi-tenancy, access control

---

## Retrieval Methods

### Dense Retrieval

Use embedding similarity (cosine or dot product) to find semantically similar chunks.

```
similarity = cosine(embed(query), embed(chunk))
```

**Pros**: Handles paraphrase and synonyms well
**Cons**: Misses exact keyword matches (acronyms, codes, proper nouns)

---

### Sparse Retrieval (BM25)

Classic keyword-based retrieval using term frequency × inverse document frequency.

**Pros**: Excellent for exact term matching
**Cons**: No semantic understanding; synonyms not matched

---

### Hybrid Retrieval (Recommended)

Combine dense + sparse scores using a weighted sum or Reciprocal Rank Fusion (RRF).

```
final_score = α × dense_score + (1 - α) × sparse_score
```

**Default**: α = 0.5; tune on your domain.

---

### Reranking

After initial retrieval of top-50 candidates, use a **cross-encoder reranker** to re-score and select the best top-5.

```
Retrieved 50 → Reranker → Top 5 most relevant
```

**Models**: `cross-encoder/ms-marco-MiniLM-L-6-v2`, `Cohere Rerank`, `bge-reranker-v2`
**Why**: Cross-encoders jointly encode query+passage, giving much higher accuracy than bi-encoders alone. Cost: adds ~50–200ms.

---

## Generation Phase

### Prompt Template

```
SYSTEM: You are a helpful assistant. Answer questions using ONLY the provided context.
If the answer is not in the context, say "I don't have enough information to answer this."
Always cite the source document for each claim.

CONTEXT:
[Source: {doc_title_1}, Page {page}]
{chunk_text_1}

[Source: {doc_title_2}, Page {page}]
{chunk_text_2}

USER: {user_question}
```

### Context Window Management

- With 5 chunks at 512 tokens each = ~2,500 tokens of context
- Reserve space for: system prompt + context + user query + response
- For long contexts: use **long-context models** (Gemini 1.5, Claude 3.5) or **map-reduce summarization**

---

## Advanced RAG Patterns

### Corrective RAG (CRAG)

After retrieval, a grader LLM evaluates whether retrieved documents are relevant. If not relevant, it triggers a web search fallback.

📄 [Shi et al., 2024 — CRAG](https://arxiv.org/abs/2401.15884)

---

### Self-RAG

The model generates a response and self-critiques it: "Is this response supported by the retrieved context?" If not, it retrieves again.

📄 [Asai et al., 2023 — Self-RAG](https://arxiv.org/abs/2310.11511)

---

### HyDE (Hypothetical Document Embedding)

Generate a hypothetical ideal answer, embed that, then search for real chunks similar to the hypothetical.

```
Query → LLM generates hypothetical answer → Embed hypothesis → Retrieve real docs
```

**Why**: The hypothetical answer's embedding is often a better query vector than the original question.

📄 [Gao et al., 2022 — HyDE](https://arxiv.org/abs/2212.10496)

---

### Multi-Hop RAG

For questions requiring reasoning across multiple documents. The agent retrieves, reads, identifies what's still missing, and retrieves again.

```
Question: "Who founded the company that acquired Slack?"

Hop 1: Retrieve docs about Slack → Find "Salesforce acquired Slack"
Hop 2: Retrieve docs about Salesforce → Find "Marc Benioff founded Salesforce"
Answer: Marc Benioff
```

---

### RAG Fusion

Run multiple query variations in parallel, retrieve for each, then merge and rerank results.

```
Original query → Query expander (LLM) → [Q1, Q2, Q3, Q4]
                                              ↓
                               Retrieve for each → Merge → Rerank → Top-K
```

---

## Evaluation

Use **RAGAS** (Retrieval Augmented Generation Assessment) framework:

| Metric | What it measures | How |
| :--- | :--- | :--- |
| **Faithfulness** | Does the answer stick to retrieved context? | LLM checks for unsupported claims |
| **Answer Relevance** | Is the answer relevant to the question? | Embed answer + question → cosine sim |
| **Context Recall** | Was all relevant info retrieved? | Compare vs. ground truth |
| **Context Precision** | Were retrieved chunks actually used? | Check which chunks were cited |
| **Answer Correctness** | Is the answer factually correct? | Compare vs. ground truth answer |

**Tools**: [RAGAS](https://github.com/explodinggradients/ragas), [TruLens](https://github.com/truera/trulens), [DeepEval](https://github.com/confident-ai/deepeval)

---

## Tooling & Stacks

### Full Stack Options

| Stack | Components | Best For |
| :--- | :--- | :--- |
| **LangChain + Pinecone** | LangChain orchestration + Pinecone vector DB | Quick production start |
| **LlamaIndex + Qdrant** | LlamaIndex data connectors + Qdrant | Complex document hierarchies |
| **Haystack + OpenSearch** | Haystack pipeline + OpenSearch | Enterprise search replacement |
| **DSPy + pgvector** | Programmatic RAG optimization + Postgres | Self-optimizing RAG |

### Observability

| Tool | Purpose |
| :--- | :--- |
| LangSmith | Trace every retrieval + generation step |
| Helicone | Cost + latency tracking |
| Arize Phoenix | RAG-specific observability |
| RAGAS | Automated RAG evaluation |

---

## TPM Perspective

### RAG Program Milestones

| Milestone | Description | Success Criteria |
| :--- | :--- | :--- |
| Data audit | Catalog all knowledge sources; assess quality | ≥80% of docs parseable cleanly |
| MVP pipeline | End-to-end RAG with manual QA on 50 questions | Answer relevance ≥70% |
| Retrieval tuning | Optimize chunking, embeddings, hybrid search | Context recall ≥80% |
| Generation tuning | Prompt optimization, citation format | Faithfulness ≥85% |
| Eval harness | Automated RAGAS scoring on golden dataset | All 5 metrics tracked continuously |
| Production | Low-latency serving, monitoring, alerts | P95 latency <2s; uptime ≥99.9% |

### Key Decisions & Tradeoffs

| Decision | Option A | Option B | Recommendation |
| :--- | :--- | :--- | :--- |
| Hosting | Managed vector DB | Self-hosted | Managed for speed; self-hosted for cost at scale |
| Retrieval | Dense only | Hybrid | Hybrid almost always wins |
| Chunk size | Small (256) | Large (1024) | Test empirically; start at 512 |
| Reranking | Skip | Add cross-encoder | Add reranking if quality matters more than latency |

---

## Key Papers & Resources

| Resource | Link |
| :--- | :--- |
| RAG: Lewis et al. (2020) — original paper | [arxiv.org/abs/2005.11401](https://arxiv.org/abs/2005.11401) |
| Self-RAG (2023) | [arxiv.org/abs/2310.11511](https://arxiv.org/abs/2310.11511) |
| CRAG (2024) | [arxiv.org/abs/2401.15884](https://arxiv.org/abs/2401.15884) |
| HyDE (2022) | [arxiv.org/abs/2212.10496](https://arxiv.org/abs/2212.10496) |
| RAGAS Paper (2023) | [arxiv.org/abs/2309.15217](https://arxiv.org/abs/2309.15217) |
| Chunking Survey (2024) | [arxiv.org/abs/2404.16811](https://arxiv.org/abs/2404.16811) |
| MTEB Leaderboard | [huggingface.co/spaces/mteb/leaderboard](https://huggingface.co/spaces/mteb/leaderboard) |
| Lilian Weng — RAG Blog | [lilianweng.github.io/posts/2023-09-19-rag](https://lilianweng.github.io/posts/2023-09-19-rag/) |
| LangChain RAG Tutorials | [python.langchain.com/docs/tutorials/rag](https://python.langchain.com/docs/tutorials/rag/) |
