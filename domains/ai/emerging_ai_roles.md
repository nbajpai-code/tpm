# Emerging AI Roles — Career Guide

> A comprehensive overview of the roles being created by the AI revolution — what each role does, the skills required, career paths, and how they interact within an AI-first organization.

---

## 📋 Table of Contents

- [The AI Org Landscape](#the-ai-org-landscape)
- [Role Deep-Dives](#role-deep-dives)
  - [AI/ML Engineer](#1-aiml-engineer)
  - [Research Engineer / Research Scientist](#2-research-engineer--research-scientist)
  - [Applied Scientist](#3-applied-scientist)
  - [AI Safety & Alignment Engineer](#4-ai-safety--alignment-engineer)
  - [AI Evaluations Engineer](#5-ai-evaluations-engineer)
  - [AI Infrastructure Engineer](#6-ai-infrastructure-engineer)
  - [AI Product Manager](#7-ai-product-manager)
  - [AI Technical Program Manager (AI TPM)](#8-ai-technical-program-manager-ai-tpm)
  - [Prompt Engineer](#9-prompt-engineer)
  - [AI Data Engineer](#10-ai-data-engineer)
- [Skill Maps by Role](#skill-maps-by-role)
- [Compensation & Market Context](#compensation--market-context)
- [Career Path Transitions](#career-path-transitions)
- [How Roles Interact](#how-roles-interact)

---

## The AI Org Landscape

```
┌────────────────────────────────────────────────────────────────────┐
│                        AI-First Organization                        │
│                                                                    │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────────────────┐ │
│  │   Research   │  │  Applied AI  │  │     AI Platform & Infra  │ │
│  │              │  │              │  │                          │ │
│  │ • Research   │  │ • Applied    │  │ • AI Infra Engineer      │ │
│  │   Scientist  │  │   Scientist  │  │ • MLOps Engineer         │ │
│  │ • Research   │  │ • AI/ML      │  │ • Data Engineer          │ │
│  │   Engineer   │  │   Engineer   │  │ • Platform Engineer      │ │
│  └──────────────┘  └──────────────┘  └──────────────────────────┘ │
│                                                                    │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────────────────┐ │
│  │  AI Safety & │  │  AI Product  │  │       AI Program         │ │
│  │  Alignment   │  │              │  │                          │ │
│  │              │  │ • AI Product │  │ • AI TPM                 │ │
│  │ • Safety Eng │  │   Manager    │  │ • Program Manager        │ │
│  │ • Evals Eng  │  │ • Prompt Eng │  │ • Release Manager        │ │
│  │ • Red Teamer │  │              │  │                          │ │
│  └──────────────┘  └──────────────┘  └──────────────────────────┘ │
└────────────────────────────────────────────────────────────────────┘
```

---

## Role Deep-Dives

### 1. AI/ML Engineer

**Also called**: Machine Learning Engineer (MLE), Applied ML Engineer

**What they do**: Build the systems that train, serve, and maintain machine learning models in production. Bridge the gap between research prototypes and scalable production systems.

#### Day-to-Day Responsibilities
- Implement and optimize model training pipelines
- Build model serving infrastructure (APIs, batch inference, streaming)
- Write data preprocessing and feature engineering code
- Implement A/B testing for model variants
- Debug model performance regressions
- Collaborate with researchers to productionize experiments

#### Core Skills
| Skill Category | Specific Skills |
| :--- | :--- |
| **ML Frameworks** | PyTorch, JAX, TensorFlow |
| **Production Serving** | vLLM, TorchServe, TGI, Triton |
| **Distributed Training** | FSDP, DeepSpeed, Megatron |
| **Data Engineering** | Spark, Beam, Arrow, Parquet |
| **Infrastructure** | Kubernetes, Docker, cloud (GCP/AWS/Azure) |
| **Software Engineering** | Python (expert), Go/C++ (intermediate) |
| **MLOps** | MLflow, W&B, Kubeflow, Airflow |

#### Senior Career Path
`MLE → Senior MLE → Staff MLE → Principal MLE → Distinguished Engineer`

---

### 2. Research Engineer / Research Scientist

**What they do**: Push the boundaries of AI capability through novel algorithms, architectures, and training methods. Publish papers; turn ideas into working prototypes.

#### Research Engineer vs. Research Scientist

| Dimension | Research Engineer | Research Scientist |
| :--- | :--- | :--- |
| **Primary output** | Working code + experiments | Papers + insights |
| **Background** | CS/Engineering degree | PhD in ML/AI/Stats |
| **Day-to-day** | Implement experiments, build tooling | Design experiments, analyze results |
| **Industry examples** | Google Brain RE, OpenAI RE | Anthropic Researcher, DeepMind Scientist |

#### Core Skills (Research Engineer)
- Deep ML framework expertise (PyTorch, JAX)
- Reading and implementing papers quickly
- Experiment design and statistical rigor
- Performance optimization (CUDA, XLA)
- Scientific writing and communication

---

### 3. Applied Scientist

**Also called**: Applied Research Scientist, Senior Applied Scientist (Amazon title)

**What they do**: Apply ML/AI techniques to solve specific business problems. Closer to production than pure researchers; closer to research than standard MLEs.

#### Core Responsibilities
- Formulate business problems as ML problems
- Design and run experiments to validate approaches
- Collaborate with engineering to deploy solutions
- Write internal research reports (may publish externally)

#### Core Skills
- Strong statistics and ML theory
- Domain expertise (NLP, CV, RecSys, etc.)
- Production-awareness (not just notebook-based work)
- Stakeholder communication

---

### 4. AI Safety & Alignment Engineer

**One of the fastest-growing roles in AI** — ensures AI systems behave safely, reliably, and in alignment with human values.

#### What They Do
- Design and run **red-teaming** exercises to find failure modes
- Build **evaluation harnesses** for safety-relevant behaviors
- Contribute to **alignment training** (RLHF, Constitutional AI, RLAIF)
- Write **safety policies** and **model cards**
- Monitor deployed models for behavioral drift
- Research novel safety techniques (interpretability, anomaly detection)

#### Sub-Specializations

| Specialization | Focus |
| :--- | :--- |
| **Red Teamer** | Adversarially probe models; find jailbreaks, harmful outputs |
| **Interpretability Researcher** | Understand what's happening inside models (mechanistic interpretability) |
| **Alignment Researcher** | Develop new RLHF/RLAIF/Constitutional AI methods |
| **Policy & Trust** | Write guidelines, usage policies, content moderation frameworks |

#### Core Skills
- Deep understanding of LLM training (especially post-training)
- Adversarial thinking and red-teaming methodology
- Statistical evaluation design
- Familiarity with policy/ethics frameworks (not required but valuable)
- Security mindset

#### Key Organizations
Anthropic, DeepMind Safety, OpenAI Safety, ARC Evals, METR, Center for AI Safety, Apollo Research

---

### 5. AI Evaluations Engineer

**Also called**: Evals Engineer, AI QA Engineer, Benchmarking Engineer

**What they do**: Design, build, and run systematic evaluations of LLM behavior — the "QA" function for AI systems.

#### Why This Role Exists

Traditional software has deterministic tests. AI systems produce probabilistic, open-ended outputs that require probabilistic evaluation:
- Did the model answer correctly? (accuracy)
- Was the answer helpful? (quality)
- Did it stay in character? (consistency)
- Did it refuse harmful requests correctly? (safety)
- Did it hallucinate? (faithfulness)

#### Core Responsibilities
- Design **evaluation datasets** (golden datasets, adversarial sets, edge cases)
- Build **eval harnesses** that run hundreds/thousands of test cases automatically
- Implement **LLM-as-judge** pipelines for scalable quality assessment
- Define and track **quality metrics** across model versions
- Gate model releases on eval thresholds (go/no-go criteria)
- **Contamination checking**: ensure eval sets aren't in training data

#### Core Skills
| Area | Skills |
| :--- | :--- |
| **Evaluation design** | Benchmark construction, statistical validity, rubric design |
| **LLM-as-judge** | Prompt design for consistent judging, bias mitigation |
| **Data engineering** | Golden dataset management, versioning, contamination checks |
| **Statistical analysis** | Confidence intervals, significance testing, effect sizes |
| **Tooling** | RAGAS, TruLens, DeepEval, Braintrust, LangSmith |

#### Key Frameworks and Tools

| Tool | Purpose |
| :--- | :--- |
| [lm-evaluation-harness](https://github.com/EleutherAI/lm-evaluation-harness) | Run any model on standard benchmarks |
| [RAGAS](https://github.com/explodinggradients/ragas) | RAG-specific evaluation |
| [Braintrust](https://braintrust.dev) | Eval platform with LLM-as-judge |
| [DeepEval](https://github.com/confident-ai/deepeval) | Unit-test-style evals for LLMs |
| [OpenAI Evals](https://github.com/openai/evals) | Eval framework from OpenAI |

---

### 6. AI Infrastructure Engineer

**Also called**: MLOps Engineer, AI Platform Engineer, Foundation Model Infra

**What they do**: Build and maintain the systems that make AI possible at scale — training infrastructure, serving infrastructure, data pipelines, and model lifecycle management.

#### Responsibilities by Scope

| Scope | Responsibilities |
| :--- | :--- |
| **Training Infra** | GPU cluster management, distributed training frameworks, checkpoint storage |
| **Serving Infra** | Model deployment, auto-scaling, latency optimization, KV cache management |
| **Data Infra** | Data pipelines, feature stores, dataset versioning |
| **MLOps** | Experiment tracking, model registry, CI/CD for models, monitoring |

#### Core Skills
- Kubernetes, Slurm (HPC job scheduling)
- GPU programming and optimization (CUDA, Triton)
- Distributed systems (Kafka, Flink, Spark)
- Cloud infrastructure (GCP TPUs, AWS Trainium, NVIDIA DGX)
- Observability (Prometheus, Grafana, OpenTelemetry)

---

### 7. AI Product Manager

**What they do**: Define the vision, roadmap, and success metrics for AI-powered products. Must deeply understand both user needs and AI capabilities/limitations.

#### How AI PM Differs from Traditional PM

| Dimension | Traditional PM | AI PM |
| :--- | :--- | :--- |
| **Output** | Deterministic features | Probabilistic AI behaviors |
| **Success metrics** | Conversion, retention, NPS | Quality, hallucination rate, user trust |
| **Risk model** | Feature bugs, downtime | Model bias, safety failures, hallucination |
| **Experimentation** | A/B tests on UX | Model A/B tests + prompt experiments |
| **Backlog** | User stories | Capability improvements, data quality, evals |

#### AI PM Unique Responsibilities
- Define **quality acceptance criteria** for AI features (not just "does it work")
- Own the **eval strategy** for shipped AI features
- Make **latency-quality-cost tradeoffs** explicit
- Manage **responsible AI** checklists (bias, fairness, privacy)
- Communicate AI limitations honestly to users

---

### 8. AI Technical Program Manager (AI TPM)

**What they do**: Drive complex, cross-functional AI programs from model development to production deployment. Requires understanding all of the above roles and how they interact.

#### Unique AI TPM Challenges

| Challenge | Why It's Different |
| :--- | :--- |
| **Research uncertainty** | AI R&D timelines are inherently unpredictable; plans must be probabilistic |
| **Model risk** | A bad model release can cause reputational and safety harm |
| **Data governance** | Must understand PII, data licensing, contamination, consent |
| **Multi-disciplinary teams** | Research, engineering, safety, legal, policy, comms all involved |
| **Non-deterministic systems** | Testing and QA look fundamentally different |

#### AI TPM Competency Map

| Competency | Key Skills |
| :--- | :--- |
| **AI domain knowledge** | All topics in this `domains/ai/` folder |
| **Program execution** | Critical path, risk management, dependency tracking |
| **Data governance** | PII, licensing, consent, contamination |
| **Responsible AI** | Bias/fairness audits, model cards, safety checklists |
| **Stakeholder alignment** | Translating model capability to business value and vice versa |
| **Metrics & evals** | Defining success for probabilistic systems |

---

### 9. Prompt Engineer

**What they do**: Design and optimize prompts to reliably elicit desired LLM behavior. Often a hybrid role embedded in product, research, or customer success.

> See the comprehensive [Prompt Engineering guide](./prompt_engineering.md) for full details.

#### Where This Role Lives
- **Product team**: Builds AI features via prompting
- **Customer success**: Helps enterprise customers use LLM APIs effectively
- **Research**: Probes model capabilities through prompting
- **Safety**: Finds failure modes via adversarial prompting

---

### 10. AI Data Engineer

**What they do**: Build and maintain the data pipelines that fuel AI systems — from raw data collection to clean, labeled, ready-to-train datasets.

#### Responsibilities
- Design and maintain **data ingestion pipelines** (web crawl, APIs, databases)
- Implement **data cleaning, deduplication, and filtering** at scale
- Build **annotation platforms** and manage labeler workflows
- Enforce **data governance**: PII removal, consent tracking, license management
- Maintain **dataset versioning** and reproducibility
- Build **synthetic data generation** pipelines

#### Core Skills
- Apache Spark, Beam, Flink for large-scale processing
- Data quality frameworks (Great Expectations, Soda)
- Annotation tooling (Label Studio, Scale AI, Toloka)
- Python (expert), SQL (expert)
- Cloud storage (S3, GCS) and data lakehouse (Delta Lake, Iceberg)

---

## Skill Maps by Role

```
                 ┌── RESEARCH ──────────────────────────────────────┐
                 │ Deep math & theory      ████████████████████████  │
                 │ ML frameworks           ████████████████████████  │
                 │ Software engineering    █████████████            │
                 │ Systems / infra         ███████                  │
                 │ Product / biz           ████                     │
                 └──────────────────────────────────────────────────┘

                 ┌── ML ENGINEER ───────────────────────────────────┐
                 │ Deep math & theory      ████████████             │
                 │ ML frameworks           ████████████████████████  │
                 │ Software engineering    ████████████████████████  │
                 │ Systems / infra         ████████████████         │
                 │ Product / biz           ████                     │
                 └──────────────────────────────────────────────────┘

                 ┌── AI TPM ────────────────────────────────────────┐
                 │ Deep math & theory      ████                     │
                 │ ML frameworks           ████████                 │
                 │ Software engineering    ████████████             │
                 │ Systems / infra         ████████████             │
                 │ Program management      ████████████████████████  │
                 │ Product / biz           ████████████████████████  │
                 └──────────────────────────────────────────────────┘

                 ┌── EVALS ENGINEER ────────────────────────────────┐
                 │ Deep math & theory      ████████████             │
                 │ ML frameworks           ████████████             │
                 │ Software engineering    ████████████████         │
                 │ Statistical rigor       ████████████████████████  │
                 │ Product quality mindset ████████████████████████  │
                 └──────────────────────────────────────────────────┘
```

---

## Compensation & Market Context (2024–2025 estimates, US market)

| Role | Level | Total Compensation Range |
| :--- | :--- | :--- |
| AI/ML Engineer | Mid | \$200K–\$350K |
| AI/ML Engineer | Senior | \$350K–\$600K |
| Research Scientist | Mid | \$250K–\$450K |
| Research Scientist | Senior | \$450K–\$800K+ |
| AI Safety Engineer | Mid | \$250K–\$400K |
| Evals Engineer | Mid | \$200K–\$350K |
| AI Infra Engineer | Senior | \$350K–\$600K |
| AI TPM | Senior | \$250K–\$450K |
| AI Product Manager | Senior | \$250K–\$450K |

> ⚠️ Compensation varies significantly by company tier (frontier lab vs. startup vs. enterprise), location, and individual negotiation.

---

## Career Path Transitions

### Common Entry Points into AI Roles

```
Software Engineer ──────────────────────► AI/ML Engineer
                                               │
Data Scientist ─────────────────────────► Applied Scientist
                                               │
Academic Researcher (PhD) ──────────────► Research Scientist
                                               │
TPM (General) ──────────────────────────► AI TPM
                                               │
Product Manager ────────────────────────► AI Product Manager
                                               │
Security Engineer ──────────────────────► AI Safety Engineer
```

### Key Skills to Develop for Transition into AI

| From | Add These Skills |
| :--- | :--- |
| SWE → AI/ML Engineer | PyTorch, ML theory fundamentals, distributed training |
| Data Scientist → Applied Scientist | Production ML systems, A/B testing rigor, system design |
| TPM → AI TPM | All domains in this folder, model eval, data governance |
| SWE → Evals Engineer | Statistical testing, LLM behavior, eval dataset design |

---

## How Roles Interact

```
User Need
    │
    ▼
AI Product Manager ── defines problem & success metrics
    │
    ▼
Research Scientist ─── proposes approach & experiments
    │
    ▼
Research Engineer ──── implements experiments
    │
    ▼
Evals Engineer ──────── measures result quality
    │
    ▼
AI Safety Engineer ──── red-teams for failure modes
    │
    ▼
AI/ML Engineer ──────── productionizes the model/system
    │
    ▼
AI Infra Engineer ────── scales to production load
    │
    ▼
Data Engineer ─────────── ensures ongoing data quality
    │
AI TPM ──────────────────── coordinates all of the above
```

---

## Resources for Career Development

| Resource | Description |
| :--- | :--- |
| [fast.ai](https://fast.ai) | Practical deep learning (free) |
| [CS224N (Stanford)](https://web.stanford.edu/class/cs224n/) | NLP with Deep Learning |
| [CS229 (Stanford)](https://cs229.stanford.edu) | Machine Learning |
| [Hugging Face Course](https://huggingface.co/learn) | Transformers, fine-tuning, deployment |
| [DeepLearning.AI Specializations](https://www.deeplearning.ai) | Structured AI courses |
| [The Batch (Andrew Ng)](https://www.deeplearning.ai/the-batch/) | Weekly AI newsletter |
| [Ahead of AI (Sebastian Raschka)](https://magazine.sebastianraschka.com) | Deep technical newsletter |
| [Chip Huyen's AI Engineering](https://huyenchip.com) | Production ML blog |
| [Lilian Weng's Blog](https://lilianweng.github.io) | Deep research summaries |
| [AI Alignment Forum](https://alignmentforum.org) | Safety & alignment research |
