# LLM Pre-Training — Comprehensive Guide

> **Role Summary**: Pre-training engineers build and run the large-scale training processes that produce foundation models. This is one of the most infrastructure-intensive roles in AI — sitting at the intersection of distributed systems, data engineering, ML research, and compute economics.

---

## 📋 Table of Contents

- [What Is Pre-Training?](#what-is-pre-training)
- [Pre-Training Paradigms](#pre-training-paradigms)
- [Data Pipeline](#data-pipeline)
- [Tokenization](#tokenization)
- [Model Architecture](#model-architecture)
- [Scaling Laws](#scaling-laws)
- [Distributed Training](#distributed-training)
- [Infrastructure](#infrastructure)
- [Compute Economics](#compute-economics)
- [Open-Source Foundation Models](#open-source-foundation-models)
- [TPM Perspective](#tpm-perspective)
- [Key Papers & Resources](#key-papers--resources)

---

## What Is Pre-Training?

**Pre-training** is the first and most expensive phase of building a large language model. The model learns general-purpose language understanding and world knowledge by predicting tokens on massive text corpora (trillions of tokens).

### Pre-Training vs. Other Training Phases

```
Pre-Training          Post-Training (SFT + RLHF)     Fine-Tuning
─────────────────     ──────────────────────────      ──────────────
• Unlabeled text      • Labeled instruction data       • Task-specific data
• Trillions of        • Millions of examples           • Thousands–millions
  tokens                                                 of examples
• Weeks–months        • Days–weeks                     • Hours–days
• Massive compute     • Moderate compute               • Small–moderate compute
• Foundation model    • Aligned, helpful model         • Specialized model
```

---

## Pre-Training Paradigms

### 1. Causal Language Modeling (CLM)

Predict the next token given all previous tokens. Used by GPT, LLaMA, Gemini, Claude.

```
Input:  The cat sat on the [MASK]
Output: mat  (and learns a distribution over all next tokens)
```

The model is trained to maximize: `P(token_t | token_1, ..., token_{t-1})`

**Why it dominates**: Scales naturally to generation tasks; no architectural restrictions on output length.

---

### 2. Masked Language Modeling (MLM)

Predict randomly masked tokens using both left and right context. Used by BERT, RoBERTa.

```
Input:  The cat [MASK] on the mat.
Output: sat
```

**Best for**: Classification, NER, sentence embeddings — not generation.

---

### 3. Sequence-to-Sequence (Seq2Seq)

Encoder processes input; decoder generates output. Used by T5, BART.

```
Input (encoder):  "translate English to French: The cat sat on the mat."
Output (decoder): "Le chat s'est assis sur le tapis."
```

---

## Data Pipeline

The data pipeline is arguably more important than model architecture. **Garbage in, garbage out.**

### Data Sources

| Source | Examples | Notes |
| :--- | :--- | :--- |
| Web crawl | CommonCrawl, C4, FineWeb | Largest volume; requires heavy filtering |
| Books | Project Gutenberg, Books3 | High-quality prose |
| Code | GitHub, Stack Overflow | Essential for coding capability |
| Academic | ArXiv, PubMed, Semantic Scholar | Scientific reasoning |
| Wikipedia | All language editions | Factual, encyclopedic knowledge |
| Curated web | RedPajama, Dolma, The Pile | Pre-filtered corpora |

### Pipeline Steps

```
Raw Web Crawl
     │
     ▼
1. Language Detection (FastText)
     │
     ▼
2. Quality Filtering
   • Heuristics: min/max length, punctuation ratio, word repetition
   • Classifier: train a "good text" vs "bad text" binary classifier
     │
     ▼
3. Deduplication
   • Exact match: MD5 hash at document level
   • Near-duplicate: MinHash + LSH (SimHash)
   • N-gram overlap: suffix arrays
     │
     ▼
4. PII Scrubbing
   • Remove emails, phone numbers, SSNs, IP addresses
     │
     ▼
5. Toxicity Filtering
   • Block harmful content categories
     │
     ▼
6. Domain Mixing & Weighting
   • Assign sampling weights by source (web < books < code)
     │
     ▼
Clean Training Dataset
```

### Data Mixing Ratios (Approximate)

| Source | Llama 2 Mix | Llama 3 Mix | Notes |
| :--- | :--- | :--- | :--- |
| Web (CommonCrawl) | 67% | ~50% | Quality-filtered |
| Books | 4.5% | ~10% | High quality |
| Code (GitHub) | 4.5% | ~17% | Boosts reasoning |
| Wikipedia | 4.5% | ~5% | Factual grounding |
| ArXiv | 2.5% | ~5% | Scientific |
| StackExchange | 2% | ~3% | QA pairs |

---

## Tokenization

**Tokenizer**: Splits raw text into integer token IDs that the model processes.

### Algorithms

| Algorithm | Models | Notes |
| :--- | :--- | :--- |
| **Byte-Pair Encoding (BPE)** | GPT-2, GPT-4, LLaMA | Most common; merge frequent byte pairs |
| **WordPiece** | BERT, DistilBERT | Similar to BPE; different merge criterion |
| **SentencePiece** | T5, Gemma | Language-agnostic; works on raw bytes |
| **Tiktoken** | GPT-3.5, GPT-4 | OpenAI's fast BPE implementation |

### Vocabulary Size Impact

| Vocab Size | Tokens/Word | Trade-off |
| :--- | :--- | :--- |
| 32,000 | ~1.3 | Small vocab; longer sequences; less multilingual |
| 50,000–65,000 | ~1.1 | GPT-4 / LLaMA range; good balance |
| 100,000+ | ~1.0 | Better multilingual; larger embedding table |

---

## Model Architecture

### Transformer (Standard)

All modern LLMs are based on the **decoder-only Transformer**:

```
Input Tokens
     │
     ▼
Token Embeddings + Positional Encoding
     │
     ▼
N × Transformer Blocks:
  ├── Multi-Head Self-Attention (with causal mask)
  ├── Add & Norm (RMSNorm)
  ├── Feed-Forward Network (SwiGLU activation)
  └── Add & Norm
     │
     ▼
Linear + Softmax → Next Token Probabilities
```

### Key Architectural Innovations (2022–2025)

| Innovation | Where Used | Benefit |
| :--- | :--- | :--- |
| **Rotary Position Embedding (RoPE)** | LLaMA, Mistral, Qwen | Better long-context extrapolation |
| **Grouped Query Attention (GQA)** | LLaMA 2/3, Gemma | Reduces KV cache memory by 4–8× |
| **SwiGLU Activation** | LLaMA, PaLM | Better performance than ReLU/GELU |
| **RMSNorm (vs LayerNorm)** | LLaMA, Mistral | Faster; numerically more stable |
| **Mixture of Experts (MoE)** | Mixtral, GPT-4 (rumored) | Higher capacity without proportional compute |
| **Sliding Window Attention** | Mistral | O(n) memory for long sequences |

---

## Scaling Laws

### Kaplan et al. (2020) — Original Scaling Laws

Performance scales as a power law with:
- Model size (N parameters)
- Dataset size (D tokens)
- Compute budget (C FLOPs)

**Key insight**: Larger models are more sample-efficient.

### Chinchilla (Hoffmann et al., 2022) — Revised Laws

For a given compute budget C:
```
Optimal N ≈ C^0.5 (parameters)
Optimal D ≈ C^0.5 (tokens)
```

**Rule of thumb**: Train on **20 tokens per parameter**
- 7B model → 140B tokens optimal (Chinchilla)
- LLaMA 3 8B → trained on 15T tokens (over-trained intentionally for smaller inference cost)

### Why Over-train?

Training compute is one-time; inference is forever. Over-training produces a smaller model with better quality-per-inference-flop.

---

## Distributed Training

Training a 70B+ model requires parallelism across hundreds to thousands of GPUs.

### Types of Parallelism

| Type | What is split | When to use |
| :--- | :--- | :--- |
| **Data Parallelism (DP)** | Data batches across GPUs | Standard; each GPU has full model copy |
| **Tensor Parallelism (TP)** | Individual weight matrices | When model doesn't fit in single GPU |
| **Pipeline Parallelism (PP)** | Model layers across GPUs | Very large models; adds pipeline bubbles |
| **Sequence Parallelism** | Long sequences across GPUs | Extremely long context (>100K tokens) |
| **Expert Parallelism** | MoE experts across GPUs | Mixture-of-Experts models |

### Frameworks

| Framework | By | Highlights |
| :--- | :--- | :--- |
| **FSDP** (Fully Sharded Data Parallel) | PyTorch / Meta | Native PyTorch; simple to use |
| **DeepSpeed ZeRO** | Microsoft | ZeRO stages 1/2/3; optimizer state sharding |
| **Megatron-LM** | NVIDIA | Gold standard for largest models |
| **NeMo** | NVIDIA | Built on Megatron; enterprise-grade |
| **Axonn** | CMU | Research-focused; novel parallelism |

---

## Infrastructure

### Compute

- **GPUs**: NVIDIA H100 SXM5 (80GB HBM3) — industry standard for training
- **Interconnect**: NVLink (intra-node, 900 GB/s), InfiniBand NDR 400 (inter-node)
- **Cloud Options**: Google TPU v5, AWS Trainium, Azure ND H100

### Storage

- **Checkpoint storage**: Model weights saved every N steps; requires PB-scale object storage
- **Data storage**: Pre-tokenized data in `.bin` or `.parquet` files; streamed during training
- **Checkpoint format**: Hugging Face `safetensors` or PyTorch `state_dict`

### Fault Tolerance

- **Gradient checkpointing**: Recompute activations instead of storing them; saves 60–70% GPU memory
- **Elastic training**: Automatically redistribute work when a node fails
- **Mixed precision**: bf16 for activations + fp32 for optimizer states (master weights)

---

## Compute Economics

| Model Size | Training Tokens | Approx. H100-hours | Cloud Cost (est.) |
| :--- | :--- | :--- | :--- |
| 7B | 1T tokens | ~50,000 | ~\$500K |
| 13B | 1T tokens | ~100,000 | ~\$1M |
| 70B | 2T tokens | ~800,000 | ~\$8M |
| 405B | 15T tokens | ~10,000,000 | ~\$100M |

> ⚠️ These are rough estimates. Actual costs vary significantly by cloud provider, reserved pricing, and efficiency optimizations.

**MFU (Model FLOPs Utilization)**: % of theoretical peak compute achieved. 40–55% is considered good; 60%+ is excellent.

---

## Open-Source Foundation Models

| Model | Org | Params | Context | License |
| :--- | :--- | :--- | :--- | :--- |
| LLaMA 3.1 | Meta | 8B, 70B, 405B | 128K | Llama 3 Community |
| Mistral 7B | Mistral AI | 7B | 32K | Apache 2.0 |
| Mixtral 8×7B | Mistral AI | 47B active | 32K | Apache 2.0 |
| Gemma 2 | Google | 2B, 9B, 27B | 8K | Gemma ToS |
| Qwen 2.5 | Alibaba | 0.5B–72B | 128K | Apache 2.0 |
| DeepSeek-V3 | DeepSeek | 671B (MoE) | 128K | MIT |
| Falcon 180B | TII UAE | 180B | 2K | Falcon 180B License |

---

## TPM Perspective

### Managing a Pre-Training Run as a TPM

Pre-training runs are multi-million dollar infrastructure programs. Key TPM responsibilities:

#### Critical Path
```
Data procurement → Data pipeline → Tokenization → Cluster setup → 
Training kickoff → Milestone evals → Final eval → Model release
```

#### Key Milestones

| Milestone | Description | Go/No-Go Criteria |
| :--- | :--- | :--- |
| Data readiness | Clean, tokenized dataset loaded | All quality filters validated; no PII leaks |
| Cluster health | Training cluster passing burn-in | MFU ≥ 40%; zero node failures in 24h |
| Training kickoff | First successful training step | Loss trending down; no NaN/Inf |
| Mid-run eval | Benchmark eval at 50% compute | Loss curve on target; perplexity improving |
| Final eval | Full benchmark suite | Meets all performance targets |

#### Risk Register

| Risk | Impact | Mitigation |
| :--- | :--- | :--- |
| Node failures during run | High | Checkpoint every N steps; elastic restart |
| Loss spike / divergence | Critical | Shadow copy of last stable checkpoint; LR warmup |
| Data contamination | High | Decontaminate eval sets from training data |
| Cost overrun | High | Daily cost tracking; budget alerts at 80% |
| Cluster preemption (cloud) | Medium | Use reserved instances; checkpoint frequently |

---

## Key Papers & Resources

| Resource | Link |
| :--- | :--- |
| Attention Is All You Need (2017) | [arxiv.org/abs/1706.03762](https://arxiv.org/abs/1706.03762) |
| GPT-3 (2020) | [arxiv.org/abs/2005.14165](https://arxiv.org/abs/2005.14165) |
| Scaling Laws (Kaplan et al., 2020) | [arxiv.org/abs/2001.08361](https://arxiv.org/abs/2001.08361) |
| Chinchilla (2022) | [arxiv.org/abs/2203.15556](https://arxiv.org/abs/2203.15556) |
| LLaMA 3 Paper (2024) | [arxiv.org/abs/2407.21783](https://arxiv.org/abs/2407.21783) |
| Megatron-LM (2020) | [arxiv.org/abs/1909.08053](https://arxiv.org/abs/1909.08053) |
| DeepSpeed ZeRO (2020) | [arxiv.org/abs/1910.02054](https://arxiv.org/abs/1910.02054) |
| FineWeb dataset (2024) | [huggingface.co/datasets/HuggingFaceFW/fineweb](https://huggingface.co/datasets/HuggingFaceFW/fineweb) |
| Lilian Weng — Large Language Model Blog | [lilianweng.github.io/posts/2023-01-27-the-transformer-family-v2](https://lilianweng.github.io/posts/2023-01-27-the-transformer-family-v2/) |
