# AI Domain Resources — Index

> This folder contains comprehensive deep-dive guides on AI/ML roles, techniques, and systems — written specifically for Technical Program Managers, engineers, and practitioners working in AI-powered products.

---

## 📂 Guides in This Section

| Guide | Description |
| :--- | :--- |
| [Prompt Engineering](./prompt_engineering.md) | Techniques to steer LLM behavior: zero-shot, few-shot, CoT, ReAct, DSPy, and more |
| [Task Decomposition](./task_decomposition.md) | Breaking complex goals into executable subtasks in agentic AI systems |
| [Retrieval-Augmented Generation (RAG)](./retrieval_augmented_generation.md) | Architecture, chunking, vector DBs, advanced RAG variants, and evaluation |
| [Pre-Training](./pre_training.md) | Large-scale LLM pre-training: data, compute, distributed systems, scaling laws |
| [Post-Training](./post_training.md) | SFT → RLHF → DPO/PPO → Constitutional AI and safety alignment |
| [Fine-Tuning](./fine_tuning.md) | Full and parameter-efficient fine-tuning (LoRA, QLoRA, Adapters, PEFT) |
| [Emerging AI Roles](./emerging_ai_roles.md) | Career maps for AI Safety, Evals, AI TPM, Applied Scientist, and more |

---

## 🗺️ How These Topics Connect

```
Raw Data
   │
   ▼
[Pre-Training] ──────────────────────────────────── Foundation Model
                                                         │
                                    ┌────────────────────┤
                                    │                    │
                               [Fine-Tuning]       [Post-Training]
                               (LoRA, PEFT)       (RLHF, DPO, SFT)
                                    │                    │
                                    └─────────┬──────────┘
                                              │
                                       Aligned Model
                                              │
                          ┌───────────────────┼───────────────────┐
                          │                   │                   │
                   [RAG Pipeline]    [Task Decomposition]  [Prompt Engineering]
                   (Retrieval +      (Agentic planning,    (Steering behavior
                    Generation)       tool use, routing)    at inference time)
                          │                   │                   │
                          └───────────────────┴───────────────────┘
                                              │
                                      Final AI System
```

---

## 🧭 Which Guide Should I Read First?

| I want to... | Start here |
| :--- | :--- |
| Build a chatbot or Q&A system over my documents | [RAG](./retrieval_augmented_generation.md) |
| Make a model better at my specific task | [Fine-Tuning](./fine_tuning.md) |
| Understand how GPT-4/Gemini/Claude were trained | [Pre-Training](./pre_training.md) → [Post-Training](./post_training.md) |
| Build an AI agent that uses tools | [Task Decomposition](./task_decomposition.md) |
| Write better prompts for my team | [Prompt Engineering](./prompt_engineering.md) |
| Understand AI job roles & career paths | [Emerging AI Roles](./emerging_ai_roles.md) |
| Manage an AI program as a TPM | All of the above + [Priority Management](../priority_management.md) |

---

## 📚 Foundational Papers (Must-Read)

| Paper | What it covers |
| :--- | :--- |
| [Attention Is All You Need (2017)](https://arxiv.org/abs/1706.03762) | The Transformer architecture |
| [Language Models are Few-Shot Learners / GPT-3 (2020)](https://arxiv.org/abs/2005.14165) | In-context learning & scaling |
| [Chain-of-Thought Prompting (Wei et al., 2022)](https://arxiv.org/abs/2201.11903) | Reasoning via prompting |
| [Training language models to follow instructions (InstructGPT, 2022)](https://arxiv.org/abs/2203.02155) | RLHF & alignment |
| [Scaling Laws for Neural Language Models (2020)](https://arxiv.org/abs/2001.08361) | Compute-optimal training |
| [Chinchilla (2022)](https://arxiv.org/abs/2203.15556) | Revised scaling laws |
| [LoRA (2021)](https://arxiv.org/abs/2106.09685) | Low-rank adaptation |
| [RAG (Lewis et al., 2020)](https://arxiv.org/abs/2005.11401) | Retrieval-augmented generation |
| [ReAct (2022)](https://arxiv.org/abs/2210.03629) | Reasoning + acting in agents |
