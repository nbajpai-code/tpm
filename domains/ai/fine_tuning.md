# LLM Fine-Tuning — Comprehensive Guide

> **Role Summary**: Fine-tuning engineers adapt pre-trained or post-trained foundation models to specific tasks, domains, or behaviors. The field has shifted heavily toward **parameter-efficient** methods that achieve strong results without training all model weights.

---

## 📋 Table of Contents

- [What Is Fine-Tuning?](#what-is-fine-tuning)
- [Full Fine-Tuning vs. PEFT](#full-fine-tuning-vs-peft)
- [Parameter-Efficient Methods (PEFT)](#parameter-efficient-methods-peft)
  - [LoRA](#lora)
  - [QLoRA](#qlora)
  - [Adapters](#adapters)
  - [Prefix Tuning](#prefix-tuning)
  - [IA³](#ia)
  - [DoRA](#dora)
- [Dataset Preparation](#dataset-preparation)
- [Training Configuration](#training-configuration)
- [Evaluation](#evaluation)
- [Catastrophic Forgetting](#catastrophic-forgetting)
- [Deployment: From Weights to Production](#deployment-from-weights-to-production)
- [Tooling](#tooling)
- [TPM Perspective](#tpm-perspective)
- [Key Papers & Resources](#key-papers--resources)

---

## What Is Fine-Tuning?

**Fine-tuning** takes a pre-trained (or post-trained) model and continues training it on a smaller, task-specific or domain-specific dataset to improve its performance on that target distribution.

### When to Fine-Tune

| Situation | Use Fine-Tuning? | Alternatives |
| :--- | :--- | :--- |
| Model needs to know specialized domain jargon | ✅ Yes | RAG (for knowledge access) |
| Model needs to output a specific format consistently | ✅ Yes | Prompt engineering first |
| Need to reduce latency / cost (use smaller model) | ✅ Yes | Distillation |
| Need up-to-date world knowledge | ❌ No | RAG |
| Need to add factual knowledge | ⚠️ Sometimes | RAG is usually better |
| Model exhibits wrong behavior/style | ✅ Yes | DPO / RLHF |

### Fine-Tuning vs. RAG vs. Prompting

```
Cost to implement:  Prompting << RAG < Fine-Tuning < Pre-Training
Quality ceiling:    Prompting < RAG ≈ Fine-Tuning < Pre-Training
Data required:      None        Low      Medium        Massive
```

**Always try prompting first. Then RAG. Fine-tune only if both fall short.**

---

## Full Fine-Tuning vs. PEFT

### Full Fine-Tuning

Update all model parameters on the target dataset.

**Pros**: Maximum flexibility; can change any behavior
**Cons**:
- Requires same GPU memory as pre-training (70B model → needs 140+ GB GPU RAM for full FT)
- Expensive: ≈ 2–5× inference cost per training step
- High risk of catastrophic forgetting

### Parameter-Efficient Fine-Tuning (PEFT)

Freeze most model weights; train only a small fraction of parameters (0.1%–5%).

**Pros**:
- 10–100× less GPU memory than full fine-tuning
- Trains in hours on consumer-grade hardware
- Multiple adapters can share one base model
- Lower risk of catastrophic forgetting

**Cons**: Slightly lower performance ceiling than full fine-tuning for very large changes

---

## Parameter-Efficient Methods (PEFT)

### LoRA

**Low-Rank Adaptation** — adds small trainable rank-decomposition matrices alongside frozen pre-trained weights.

#### How It Works

For a weight matrix W ∈ ℝ^(d×k), instead of updating W directly:

```
W' = W + ΔW
ΔW = B × A   (where B ∈ ℝ^(d×r), A ∈ ℝ^(r×k), r << min(d,k))
```

- **r** = rank (typically 4–64); controls parameter count and expressiveness
- **α** = scaling factor; controls the magnitude of the update
- Only A and B are trained; W is frozen

#### LoRA Configuration

```python
from peft import LoraConfig

config = LoraConfig(
    r=16,                          # Rank
    lora_alpha=32,                 # Scaling: effective_lr = lora_alpha / r
    target_modules=["q_proj", "v_proj", "k_proj", "o_proj"],  # Which layers
    lora_dropout=0.05,
    bias="none",
    task_type="CAUSAL_LM"
)
```

#### LoRA Target Modules

| Module | Notes |
| :--- | :--- |
| `q_proj`, `v_proj` | Minimum effective set (original LoRA paper) |
| `k_proj`, `o_proj` | Adding these generally improves quality |
| `gate_proj`, `up_proj`, `down_proj` | MLP layers; include for maximum quality |

**Tip**: When in doubt, apply LoRA to ALL linear layers (use `target_modules="all-linear"`).

📄 [LoRA Paper (Hu et al., 2021)](https://arxiv.org/abs/2106.09685)

---

### QLoRA

**Quantized LoRA** — load the base model in 4-bit quantization (NF4), then apply LoRA on top.

```
Base Model (4-bit NF4, frozen) + LoRA Adapters (bf16, trainable)
```

| Configuration | VRAM Required |
| :--- | :--- |
| 7B full fine-tune (bf16) | ~80 GB |
| 7B QLoRA (4-bit + LoRA) | ~8 GB |
| 70B QLoRA (4-bit + LoRA) | ~48 GB |

**Makes fine-tuning accessible on consumer GPUs** (A100 40GB, RTX 3090/4090)

📄 [QLoRA Paper (Dettmers et al., 2023)](https://arxiv.org/abs/2305.14314)

---

### Adapters

Insert small trainable feed-forward layers (adapters) after each Transformer block, with all pre-trained weights frozen.

```
Transformer Block Output → Adapter (down-project → nonlinearity → up-project) → Next Layer
```

**Trade-off vs. LoRA**: Adapters add inference latency; LoRA can be merged into weights at inference time (zero latency overhead).

📄 [Adapter-Hub (Pfeiffer et al., 2020)](https://arxiv.org/abs/2005.00247)

---

### Prefix Tuning

Prepend trainable "virtual tokens" (soft prompts) to the input sequence at each Transformer layer.

```
[prefix tokens (trainable)] + [real input tokens (frozen model)]
```

**Best for**: Tasks where the task specification can be captured in a fixed prefix.
**Weakness**: Prefix tokens consume context window length.

---

### IA³

Scales existing activations by learned vectors — even more parameter-efficient than LoRA.

```
Modified attention = (l_k ⊙ K) × (l_v ⊙ V)   (element-wise scaling)
```

**Parameters added**: ~0.01% of base model
**Best for**: Few-shot adaptation with minimal compute

📄 [IA³ (Liu et al., 2022)](https://arxiv.org/abs/2205.05638)

---

### DoRA

**Weight-Decomposed LoRA** — decomposes pre-trained weights into magnitude and direction, then fine-tunes direction with LoRA and magnitude separately.

**Advantage**: Better mimics full fine-tuning behavior; often outperforms LoRA at same rank.
📄 [DoRA (Liu et al., 2024)](https://arxiv.org/abs/2402.09353)

---

## Dataset Preparation

### The Golden Rule: Quality > Quantity

The **LIMA** paper showed that 1,000 carefully curated instruction pairs can match much larger datasets. Invest in quality filtering.

### Dataset Pipeline

```
Raw Data Sources
     │
     ▼
1. Deduplication
   • Remove exact and near-duplicate examples
   
     │
     ▼
2. Quality Filtering
   • Length filters (min/max token count)
   • Language detection
   • Instruction quality classifier (train on golden vs. poor examples)
   
     │
     ▼
3. Format Standardization
   • Convert to chat template (LLaMA-3 Instruct, ChatML, Alpaca)
   
     │
     ▼
4. Train / Val Split
   • 90–95% train, 5–10% val
   • Ensure val set has no contamination from train
   
     │
     ▼
5. Data Card Documentation
   • Size, sources, licenses, preprocessing steps, exclusion criteria
```

### Common Open Datasets for SFT

| Dataset | Size | Notes |
| :--- | :--- | :--- |
| OpenHermes 2.5 | 1M | High-quality synthetic; GPT-4 generated |
| SlimOrca | 500K | Cleaned FLAN-based instruction data |
| Ultrachat 200K | 200K | Multi-turn conversation |
| CodeAlpaca | 20K | Code instruction following |
| MathInstruct | 260K | Math reasoning across curricula |
| ShareGPT | 90K | Real ChatGPT conversations |

---

## Training Configuration

### Hyperparameters

| Hyperparameter | Recommended Starting Point | Notes |
| :--- | :--- | :--- |
| Learning rate | 2e-4 (LoRA), 1e-5 (full) | Use cosine decay with warmup |
| Batch size | 8–32 per device | Larger = more stable but more memory |
| Gradient accumulation | 4–16 steps | Effective batch = batch × accumulation |
| Epochs | 1–3 | More than 3 usually overfits |
| LoRA rank (r) | 16–64 | Higher = more capacity |
| LoRA alpha | 2× rank | Standard scaling |
| Warmup ratio | 0.03–0.05 | 3–5% of total steps |
| Weight decay | 0.001–0.01 | Regularization |

### Training Recipe

```python
from transformers import TrainingArguments
from trl import SFTTrainer

args = TrainingArguments(
    output_dir="./output",
    num_train_epochs=2,
    per_device_train_batch_size=4,
    gradient_accumulation_steps=8,          # Effective batch = 32
    learning_rate=2e-4,
    lr_scheduler_type="cosine",
    warmup_ratio=0.03,
    bf16=True,                              # Use bf16 on Ampere+
    gradient_checkpointing=True,            # Save memory
    logging_steps=10,
    eval_strategy="steps",
    eval_steps=100,
    save_strategy="steps",
    save_steps=200,
    report_to="wandb",
)
```

---

## Evaluation

### Automated Metrics

| Metric | Task | Tool |
| :--- | :--- | :--- |
| Perplexity (val loss) | Language modeling | Built-in |
| MMLU accuracy | General knowledge | lm-evaluation-harness |
| HumanEval pass@1 | Code generation | OpenAI HumanEval |
| GSM8K accuracy | Math reasoning | lm-evaluation-harness |
| ROUGE-L | Summarization | `evaluate` library |
| Task-specific F1/accuracy | Custom task | Custom harness |

### LLM-as-Judge Evaluation

Use GPT-4 or a stronger model to rate fine-tuned model outputs on a rubric.

```
System: You are a judge evaluating response quality.
Rate the response on a scale of 1-5 for: Accuracy, Helpfulness, Format.

Prompt: {original_prompt}
Response: {model_output}

Rating (JSON): {"accuracy": X, "helpfulness": X, "format": X}
```

---

## Catastrophic Forgetting

Fine-tuning on a narrow domain can degrade performance on general tasks.

### Detection

Run a **regression eval** on general benchmarks (MMLU, HumanEval) before and after fine-tuning.

### Mitigation Strategies

| Strategy | Description |
| :--- | :--- |
| **Data mixing** | Mix 10–20% general data with domain-specific data |
| **LoRA (PEFT)** | Frozen base weights preserve general capability |
| **Elastic Weight Consolidation (EWC)** | Penalize changes to weights important for old tasks |
| **Progressive training** | Start with general instruction data; gradually add domain data |
| **Low learning rate** | Slower updates reduce forgetting |

---

## Deployment: From Weights to Production

### Merging LoRA Adapters

```python
from peft import PeftModel

base_model = AutoModelForCausalLM.from_pretrained("meta-llama/Meta-Llama-3-8B")
model = PeftModel.from_pretrained(base_model, "./lora-adapter")
merged_model = model.merge_and_unload()  # Merge adapter into base weights
merged_model.save_pretrained("./merged-model")
```

**After merging**: Zero inference latency overhead vs. base model.

### Quantization for Serving

| Format | Size Reduction | Quality Loss | Tool |
| :--- | :--- | :--- | :--- |
| fp16 → int8 | 50% | Minimal | bitsandbytes |
| fp16 → int4 (GPTQ) | 75% | Low | AutoGPTQ |
| fp16 → int4 (AWQ) | 75% | Very Low | AutoAWQ |
| GGUF (llama.cpp) | 50–75% | Configurable | llama.cpp |

### Serving Infrastructure

| Tool | Best For |
| :--- | :--- |
| vLLM | High-throughput serving; PagedAttention |
| TGI (Hugging Face) | Production serving with streaming |
| Ollama | Local / developer serving |
| TensorRT-LLM (NVIDIA) | Maximum GPU throughput |

---

## Tooling

| Tool | Purpose | Notes |
| :--- | :--- | :--- |
| [PEFT (HuggingFace)](https://github.com/huggingface/peft) | LoRA, QLoRA, Adapters, IA³ | The standard library |
| [TRL (HuggingFace)](https://github.com/huggingface/trl) | SFTTrainer, DPOTrainer | Best-in-class trainers |
| [Axolotl](https://github.com/axolotl-ai-cloud/axolotl) | Config-driven fine-tuning | Excellent UX; supports all methods |
| [LLaMA-Factory](https://github.com/hiyouga/LLaMA-Factory) | WebUI + CLI | Great for teams with less ML expertise |
| [Unsloth](https://github.com/unslothai/unsloth) | 2× faster LoRA training | Manual CUDA kernels; impressive speedups |
| [Weights & Biases](https://wandb.ai) | Experiment tracking | Industry standard |
| [lm-evaluation-harness](https://github.com/EleutherAI/lm-evaluation-harness) | Benchmark evaluation | LLaMA, GPT, all formats |

---

## TPM Perspective

### Fine-Tuning Program Checklist

#### Data Phase
- [ ] Data audit: sources, licenses, PII review
- [ ] Deduplication and quality filtering complete
- [ ] Data card documented and reviewed
- [ ] Train/val split verified (no contamination)

#### Training Phase
- [ ] Baseline established on val set
- [ ] Hyperparameter sweep (learning rate, LoRA rank)
- [ ] Experiment tracking in W&B/MLflow
- [ ] Regression eval vs. base model after every checkpoint

#### Deployment Phase
- [ ] Adapter merged and quantized
- [ ] Latency benchmark (P50, P95, P99)
- [ ] Safety eval on red-team suite
- [ ] A/B test plan ready

### Risk Register

| Risk | Likelihood | Impact | Mitigation |
| :--- | :--- | :--- | :--- |
| Training data contains PII | Medium | Critical | PII scrubbing pipeline + legal review |
| Fine-tuned model forgets general capability | Medium | High | Regression eval gates; data mixing |
| Overfitting to training set | High | Medium | Early stopping; val loss monitoring |
| License incompatibility of training data | Medium | High | Legal review of all data sources |
| Underperformance vs. prompting baseline | Medium | Medium | Always compare to well-engineered prompt |

---

## Key Papers & Resources

| Resource | Link |
| :--- | :--- |
| LoRA (2021) | [arxiv.org/abs/2106.09685](https://arxiv.org/abs/2106.09685) |
| QLoRA (2023) | [arxiv.org/abs/2305.14314](https://arxiv.org/abs/2305.14314) |
| LIMA (2023) | [arxiv.org/abs/2305.11206](https://arxiv.org/abs/2305.11206) |
| DoRA (2024) | [arxiv.org/abs/2402.09353](https://arxiv.org/abs/2402.09353) |
| IA³ (2022) | [arxiv.org/abs/2205.05638](https://arxiv.org/abs/2205.05638) |
| Axolotl Docs | [axolotl-ai-cloud.github.io/axolotl](https://axolotl-ai-cloud.github.io/axolotl/) |
| PEFT Docs | [huggingface.co/docs/peft](https://huggingface.co/docs/peft) |
| Chip Huyen — Fine-Tuning Blog | [huyenchip.com/2023/04/11/llm-engineering.html](https://huyenchip.com/2023/04/11/llm-engineering.html) |
