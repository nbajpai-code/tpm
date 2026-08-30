# LLM Post-Training — Comprehensive Guide

> **Role Summary**: Post-training engineers transform a raw pre-trained model into a safe, helpful, and aligned AI assistant. This phase uses human feedback, preference data, and safety techniques to shape model behavior without retraining from scratch.

---

## 📋 Table of Contents

- [What Is Post-Training?](#what-is-post-training)
- [The Post-Training Stack](#the-post-training-stack)
- [Supervised Fine-Tuning (SFT)](#supervised-fine-tuning-sft)
- [Reward Modeling](#reward-modeling)
- [RLHF with PPO](#rlhf-with-ppo)
- [Direct Preference Optimization (DPO)](#direct-preference-optimization-dpo)
- [ORPO & SimPO](#orpo--simpo)
- [Constitutional AI & RLAIF](#constitutional-ai--rlaif)
- [Safety Alignment](#safety-alignment)
- [Evaluation](#evaluation)
- [Tooling](#tooling)
- [TPM Perspective](#tpm-perspective)
- [Key Papers & Resources](#key-papers--resources)

---

## What Is Post-Training?

**Post-training** transforms a pre-trained base model (which only predicts tokens) into a model that follows instructions, is helpful, and avoids harmful outputs.

### The Problem with Raw Pre-Trained Models

| Property | Base Pre-Trained Model | Post-Trained Model |
| :--- | :--- | :--- |
| **Instruction following** | ❌ Continues text, ignores instructions | ✅ Follows user intent |
| **Helpfulness** | ❌ May generate irrelevant completions | ✅ Provides useful answers |
| **Harmlessness** | ❌ Repeats harmful training data | ✅ Refuses harmful requests |
| **Honesty** | ❌ Fabricates confidently | ✅ Expresses uncertainty appropriately |
| **Format** | ❌ Unstructured; no turn-taking | ✅ Conversational; well-formatted |

---

## The Post-Training Stack

```
                    Base Model (Pre-Trained)
                           │
                           ▼
              ┌─── Supervised Fine-Tuning (SFT) ───┐
              │  • Human-written instruction data   │
              │  • Trains on (prompt, response) pairs│
              └───────────────────────────────────── ┘
                           │
                           ▼
              ┌─── Reward Modeling ────────────────┐
              │  • Human preference comparisons    │
              │  • Trains reward model (RM)        │
              └───────────────────────────────────── ┘
                           │
                           ▼
              ┌─── RL from Human Feedback (RLHF) ──┐
              │  • PPO optimizes policy using RM   │
              │  • KL penalty keeps model on-track │
              └───────────────────────────────────── ┘
                           │
                     (Alternatively)
                           │
              ┌─── Direct Preference Optimization ──┐
              │  • No RL loop; no reward model      │
              │  • Train directly on preference data│
              └───────────────────────────────────── ┘
                           │
                           ▼
                   Aligned Model (ChatGPT, Claude, Gemini)
```

---

## Supervised Fine-Tuning (SFT)

SFT is the foundation of post-training. It teaches the model the *format* and *style* of instruction-following.

### Data Format

```jsonl
{"messages": [
  {"role": "system", "content": "You are a helpful assistant."},
  {"role": "user", "content": "Explain quantum entanglement in simple terms."},
  {"role": "assistant", "content": "Quantum entanglement is when two particles..."}
]}
```

### Data Sources

| Type | Description | Examples |
| :--- | :--- | :--- |
| **Human-written** | Human contractors write ideal responses | Anthropic HH-RLHF, OpenAssistant |
| **Distillation** | Generate responses from a stronger model, filter | Alpaca (GPT-4 → LLaMA), WizardLM |
| **Synthetic** | Fully AI-generated with quality filters | OpenHermes, SlimOrca |
| **Domain-specific** | Expert-curated data for specialized tasks | Medical: MedAlpaca; Code: Code Alpaca |

### SFT Best Practices

- **Quality >> Quantity**: 10K high-quality examples > 100K noisy ones (Lima paper demonstrates this)
- **Diversity**: Cover many task types (QA, summarization, coding, math, creative writing)
- **Format consistency**: Always use the same chat template (Llama-3 Instruct, Alpaca, ChatML)
- **Loss masking**: Only compute loss on assistant turns, not user/system turns

📄 [LIMA (2023): Less Is More for Alignment](https://arxiv.org/abs/2305.11206)

---

## Reward Modeling

The **reward model (RM)** learns to predict human preference — given two responses to the same prompt, which does a human prefer?

### Data Collection Process

```
1. Present prompt P to human annotators
2. Generate N candidate responses: {R1, R2, ..., RN}
3. Human ranks/compares responses: R2 > R1 > R3
4. Convert to pairwise dataset: {(P, R2, R1), (P, R2, R3), (P, R1, R3)} (chosen, rejected)
```

### Training the Reward Model

```python
# Reward model loss (Bradley-Terry preference model)
loss = -log(σ(reward(chosen) - reward(rejected)))
```

The reward model takes `(prompt, response)` → outputs a scalar reward score.

### Reward Model Quality

| Signal | Notes |
| :--- | :--- |
| **Inter-annotator agreement** | Target ≥80%; poor agreement = noisy RM |
| **Held-out accuracy** | RM should match human preferences ≥70% |
| **Calibration** | Reward scores should correlate with actual quality |

### Reward Hacking

The policy model learns to game the RM (reward hacking): it finds responses that get high reward scores but are actually bad (e.g., very long responses if length correlates with reward).

**Mitigations**:
- KL divergence penalty against the SFT model
- Ensemble of reward models
- Periodic reward model retraining

---

## RLHF with PPO

**Proximal Policy Optimization (PPO)** is the RL algorithm used to optimize the LLM using the reward model.

### The RLHF Loop

```
For each training step:
  1. Sample a prompt P from the prompt dataset
  2. Generate response R using the current policy (LLM)
  3. Score R with the reward model → reward r
  4. Compute KL divergence from SFT policy:
     KL = KL[policy(R|P) || sft_model(R|P)]
  5. Final reward = r - β × KL   (β is KL coefficient)
  6. Update policy via PPO to maximize final reward
```

### Key Hyperparameters

| Parameter | Typical Value | Role |
| :--- | :--- | :--- |
| `β` (KL coefficient) | 0.01–0.1 | Controls how far policy can deviate from SFT |
| `clip_range` (PPO) | 0.2 | Prevents too-large policy updates |
| `vf_coef` | 0.1 | Value function loss weight |
| `ppo_epochs` | 4 | Inner epochs per batch |

### PPO Challenges

- **Complexity**: Requires 4 models in GPU memory simultaneously (policy, reference SFT, reward model, value model)
- **Instability**: RL training is noisy; requires careful hyperparameter tuning
- **Reward hacking**: KL penalty must be tuned carefully
- **Compute**: 2–5× more expensive than SFT

---

## Direct Preference Optimization (DPO)

**DPO** eliminates the explicit reward model and RL loop entirely, training directly on preference data.

### Key Insight

The optimal RLHF policy has a closed-form relationship to the SFT model. DPO reparameterizes the reward in terms of the policy ratio, making the RL problem into a supervised classification problem.

### DPO Loss

```
loss = -log(σ(β × log(π_θ(chosen)/π_ref(chosen)) - β × log(π_θ(rejected)/π_ref(rejected))))
```

Where `π_θ` is the trained policy and `π_ref` is the SFT reference model.

### DPO vs. RLHF

| Dimension | RLHF + PPO | DPO |
| :--- | :--- | :--- |
| **Complexity** | High (4 models) | Low (2 models) |
| **Stability** | Tricky to tune | Much more stable |
| **Compute** | 3–5× SFT | 1.5× SFT |
| **Quality** | Excellent | Comparable or better |
| **Online learning** | ✅ Generates new responses | ❌ Offline only (fixed data) |

**Most modern open-source models now use DPO** (LLaMA 3, Mistral, Zephyr, etc.)

📄 [DPO Paper (Rafailov et al., 2023)](https://arxiv.org/abs/2305.18290)

---

## ORPO & SimPO

### ORPO (Odds Ratio Preference Optimization)

Combines SFT loss and preference loss in a single training pass — no separate SFT phase needed.

```
loss = SFT_loss + λ × preference_loss
```

**Advantage**: Single-stage training; saves GPU hours.
📄 [ORPO (2024)](https://arxiv.org/abs/2403.07691)

---

### SimPO (Simple Preference Optimization)

Removes the reference model entirely, using sequence-level reward instead.

**Advantage**: Even simpler than DPO; competitive quality.
📄 [SimPO (2024)](https://arxiv.org/abs/2405.14734)

---

## Constitutional AI & RLAIF

### Constitutional AI (Anthropic)

Instead of human preference labels, uses a **constitution** (a set of principles) to auto-generate feedback.

```
Step 1 — Supervised: 
  Human prompt → model generates response → critique using constitution → revise → SFT on revised responses

Step 2 — RL from AI Feedback (RLAIF):
  Generate (chosen, rejected) pairs using the constitution → Train reward model → PPO
```

**Key principle examples**:
- "Choose the response that is least likely to contain false information."
- "Choose the response that is least likely to be harmful."

**Benefit**: Scales feedback without human annotators for every pair.
📄 [Constitutional AI (Bai et al., 2022)](https://arxiv.org/abs/2212.08073)

---

## Safety Alignment

### The 3H Framework (Anthropic)

| Dimension | Description |
| :--- | :--- |
| **Helpful** | Provides useful, accurate, actionable information |
| **Harmless** | Refuses dangerous, unethical, or harmful requests |
| **Honest** | Expresses uncertainty; doesn't fabricate; doesn't deceive |

These three are often in tension — maximizing helpfulness can increase harm risk.

### Safety Training Techniques

| Technique | How It Works |
| :--- | :--- |
| **Harmlessness data** | Include adversarial prompts + ideal refusals in SFT data |
| **Red-teaming** | Human red teamers attack the model; failures added to training data |
| **Classifier guardrails** | Input/output classifiers detect and block policy violations |
| **Refusal training** | Explicitly train the model to refuse specific harm categories |
| **Over-refusal mitigation** | Balance safety with helpfulness; avoid over-refusing benign queries |

---

## Evaluation

### Instruction Following
- **IFEval**: Tests whether model follows explicit formatting constraints
- **MT-Bench**: Multi-turn conversation quality (GPT-4 judge)
- **AlpacaEval**: Win rate vs. GPT-4

### Safety
- **TruthfulQA**: Measures honesty / avoidance of common misconceptions
- **BBQ**: Bias benchmark for Q&A
- **HarmBench**: Tests refusal of harmful instructions
- **Red-team eval**: Custom adversarial test suite

### General Capability
- **MMLU**: 57-subject multiple choice academic knowledge
- **GSM8K**: Grade school math word problems
- **HumanEval / MBPP**: Code generation
- **BIG-Bench Hard**: Reasoning challenges

---

## Tooling

| Tool | Purpose |
| :--- | :--- |
| [TRL (Hugging Face)](https://github.com/huggingface/trl) | SFTTrainer, DPOTrainer, PPOTrainer — most widely used |
| [OpenRLHF](https://github.com/OpenRLHF/OpenRLHF) | Large-scale RLHF framework (Ray-based) |
| [Axolotl](https://github.com/axolotl-ai-cloud/axolotl) | Config-driven SFT + DPO; great UX |
| [LLaMA-Factory](https://github.com/hiyouga/LLaMA-Factory) | WebUI + all training methods |
| [DeepSpeed-Chat](https://github.com/microsoft/DeepSpeedExamples) | End-to-end RLHF pipeline |
| [Weights & Biases](https://wandb.ai) | Experiment tracking for all training runs |

---

## TPM Perspective

### Managing a Post-Training Program

#### The Annotation Pipeline (Critical Path)

```
Prompt collection → Annotator recruiting → Annotation guidelines → 
QA review → Data delivery → Model training → Eval → Iteration
```

**TPM Key Risks**:

| Risk | Impact | Mitigation |
| :--- | :--- | :--- |
| Annotator quality inconsistency | High | Inter-annotator agreement checks; regular calibration |
| Annotation vendor delays | High | Buffer 20% time; parallel vendor tracks |
| Safety regressions after updates | Critical | Automated red-team eval suite on every checkpoint |
| Reward hacking | Medium | Monitor KL divergence; human eval on live samples |
| Data contamination | High | Hash training data; remove benchmark examples |

#### Model Versioning

- Treat every checkpoint as a release candidate
- Gate on: MMLU ≥ X, HarmBench ≤ Y, MT-Bench ≥ Z
- Maintain a **model card** for every released version

---

## Key Papers & Resources

| Resource | Link |
| :--- | :--- |
| InstructGPT / RLHF (2022) | [arxiv.org/abs/2203.02155](https://arxiv.org/abs/2203.02155) |
| Constitutional AI (2022) | [arxiv.org/abs/2212.08073](https://arxiv.org/abs/2212.08073) |
| DPO (2023) | [arxiv.org/abs/2305.18290](https://arxiv.org/abs/2305.18290) |
| LIMA (2023) | [arxiv.org/abs/2305.11206](https://arxiv.org/abs/2305.11206) |
| ORPO (2024) | [arxiv.org/abs/2403.07691](https://arxiv.org/abs/2403.07691) |
| SimPO (2024) | [arxiv.org/abs/2405.14734](https://arxiv.org/abs/2405.14734) |
| Zephyr / DPO applied (2023) | [arxiv.org/abs/2310.16944](https://arxiv.org/abs/2310.16944) |
| TRL Documentation | [huggingface.co/docs/trl](https://huggingface.co/docs/trl) |
| Lilian Weng — RLHF Blog | [lilianweng.github.io/posts/2023-01-27-RLHF](https://lilianweng.github.io/posts/2023-01-27-the-transformer-family-v2/) |
| Chip Huyen — RLHF Blog | [huyenchip.com/2023/05/02/rlhf.html](https://huyenchip.com/2023/05/02/rlhf.html) |
