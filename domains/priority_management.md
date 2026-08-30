# Priority Management — Comprehensive Guide

> **Core TPM Superpower**: Priority management is the ability to make explicit, defensible decisions about what gets done first — balancing business value, user impact, technical risk, and organizational capacity. This guide covers frameworks, tools, anti-patterns, and AI-program-specific considerations.

---

## 📋 Table of Contents

- [Why Priority Management Is a TPM Superpower](#why-priority-management-is-a-tpm-superpower)
- [Classic Prioritization Frameworks](#classic-prioritization-frameworks)
  - [RICE Scoring](#1-rice-scoring)
  - [ICE Scoring](#2-ice-scoring)
  - [MoSCoW](#3-moscow)
  - [Kano Model](#4-kano-model)
  - [WSJF (Weighted Shortest Job First)](#5-wsjf-weighted-shortest-job-first)
  - [Opportunity Scoring](#6-opportunity-scoring)
- [Strategic Priority Tools](#strategic-priority-tools)
  - [Effort–Impact Matrix](#effort-impact-matrix)
  - [Cost of Delay](#cost-of-delay)
  - [OKR Alignment Cascade](#okr-alignment-cascade)
  - [Value vs. Risk Quadrant](#value-vs-risk-quadrant)
- [AI Program Priority Considerations](#ai-program-priority-considerations)
- [Stakeholder Alignment Techniques](#stakeholder-alignment-techniques)
- [Anti-Patterns](#anti-patterns)
- [Priority Management Toolkit](#priority-management-toolkit)
- [Templates](#templates)

---

## Why Priority Management Is a TPM Superpower

Every engineering organization has **more work than capacity**. Without explicit prioritization:

- Teams build the loudest stakeholder's request, not the highest-value item
- Critical path work gets blocked by nice-to-have features
- Deadline failures become unpredictable
- Engineers burn out on low-impact work

A TPM's role is to make priority **explicit, quantified (where possible), and consensus-driven** — so the team can move fast with confidence.

### The Priority Management Flywheel

```
Clear priorities
      │
      ▼
Team executes with focus ──► Faster delivery
      │
      ▼
Results demonstrate value ──► Stakeholder trust
      │
      ▼
Easier to say "no" to lower-value work
      │
      ▼
Better priorities (repeat)
```

---

## Classic Prioritization Frameworks

### 1. RICE Scoring

**RICE** quantifies priority across four dimensions:

```
RICE Score = (Reach × Impact × Confidence) / Effort
```

| Factor | What It Means | How to Estimate |
| :--- | :--- | :--- |
| **Reach** | How many users/events affected per time period | DAU, MAU, transactions/month |
| **Impact** | Effect per user (1=minimal, 2=low, 3=medium, 5=high, 10=massive) | Intuition + data |
| **Confidence** | How certain are you? (100%=high, 80%=medium, 50%=low) | Evidence quality |
| **Effort** | Person-months of work | Engineering estimate |

**Example**:
| Initiative | Reach | Impact | Confidence | Effort | RICE Score |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Feature A | 10,000 | 3 | 80% | 2 | **12,000** |
| Feature B | 50,000 | 1 | 50% | 5 | **5,000** |
| Feature C | 5,000 | 5 | 100% | 1 | **25,000** ← prioritize |

**Best for**: Feature roadmap prioritization with data to back estimates
**Weakness**: Numbers are subjective; can be gamed

---

### 2. ICE Scoring

A simpler version of RICE — faster to compute, less precise.

```
ICE Score = Impact × Confidence × Ease
```

| Factor | Scale | Description |
| :--- | :--- | :--- |
| **Impact** | 1–10 | Business value if successful |
| **Confidence** | 1–10 | Probability of success |
| **Ease** | 1–10 | How easy to implement (10 = trivial) |

**Best for**: Early-stage ideas, quick triage sessions
**Weakness**: Very subjective; consistent calibration required across team

---

### 3. MoSCoW

Categorizes every item into one of four buckets:

| Category | Meaning | % of Capacity (guideline) |
| :--- | :--- | :--- |
| **Must Have** | Non-negotiable; release is blocked without it | 60% |
| **Should Have** | High value; not blocking but important | 20% |
| **Could Have** | Nice to have; cut if time runs short | 15% |
| **Won't Have (this time)** | Explicitly out of scope for this cycle | — |

**Key discipline**: "Must Have" items should be the minimum to deliver value. Teams often inflate "Must" — challenge every item here.

**Best for**: Scoping releases, MVP definitions, stakeholder negotiations
**Weakness**: Binary; doesn't quantify relative value within buckets

---

### 4. Kano Model

Classifies features by how they affect **user satisfaction**:

| Category | Description | Example |
| :--- | :--- | :--- |
| **Basic (Must-be)** | Expected; absence causes dissatisfaction | App doesn't crash |
| **Performance (Linear)** | More = better; directly proportional to satisfaction | Faster load time |
| **Delighters (Attractive)** | Unexpected; causes delight if present, no dissatisfaction if absent | Personalized greeting |
| **Indifferent** | Users don't care either way | Admin-only settings |
| **Reverse** | Some users like it, others hate it | Auto-play videos |

**How to use**:
1. Survey users: "How would you feel if this feature was present? Absent?"
2. Plot on Kano matrix
3. Prioritize: Basic → Performance (high-ROI) → Delighters (differentiators)

**Best for**: Product strategy, feature definition, UX decisions
**Weakness**: Requires user research; time-consuming

---

### 5. WSJF (Weighted Shortest Job First)

From **SAFe (Scaled Agile Framework)**. Prioritizes work that delivers the most value the fastest.

```
WSJF = Cost of Delay / Job Size (Duration)
```

**Cost of Delay** is composed of:
- User-business value (1–10)
- Time criticality (1–10) — does value decay over time?
- Risk reduction / opportunity enablement (1–10)

**Example**:
| Item | User-Biz Value | Time Criticality | Risk Reduction | Cost of Delay | Job Size | WSJF |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| Compliance feature | 3 | 10 | 8 | 21 | 1 | **21** |
| UI redesign | 8 | 3 | 1 | 12 | 5 | **2.4** |
| API performance | 6 | 5 | 3 | 14 | 2 | **7** |

**Best for**: Program-level backlog in SAFe; makes time-sensitivity explicit
**Weakness**: Estimating "Cost of Delay" is difficult; requires team calibration

---

### 6. Opportunity Scoring

Based on Tony Ulwick's "Jobs-to-be-Done" framework. Finds the highest-opportunity improvements.

```
Opportunity Score = Importance + max(Importance - Satisfaction, 0)
```

| Job to be Done | Importance (1–10) | Satisfaction (1–10) | Opportunity |
| :--- | :--- | :--- | :--- |
| Search quickly | 9 | 4 | **9 + (9-4) = 14** ← High opportunity |
| Export results | 7 | 7 | **7 + 0 = 7** |
| Customize dashboard | 5 | 3 | **5 + 2 = 7** |

**Best for**: Product discovery, understanding where users are underserved
**Weakness**: Requires survey data from real users

---

## Strategic Priority Tools

### Effort–Impact Matrix

A **2×2 matrix** for rapid visual triage:

```
HIGH │  Schedule &      │  Quick Wins ★     │
     │  Plan Carefully  │  (Do These Now)   │
IMPACT│──────────────────┼───────────────────│
     │  Thankless Tasks  │  Fill-In Tasks   │
LOW  │  (Consider Skip) │  (Do If Time)    │
     └──────────────────┴───────────────────┘
              HIGH               LOW
                      EFFORT
```

**Quadrant actions**:
- **Low Effort, High Impact (Quick Wins)**: Do immediately
- **High Effort, High Impact (Major Projects)**: Plan carefully; this is the core roadmap
- **Low Effort, Low Impact (Fill-Ins)**: Do in spare time or delegate
- **High Effort, Low Impact (Thankless Tasks)**: Avoid or eliminate

---

### Cost of Delay

**Cost of Delay (CoD)** makes the financial or strategic cost of lateness explicit.

Types of delay cost curves:

```
Standard (linear):   Urgency bump:      Fixed date:        Intangible:
─────────────────    ──────────────     ─────────────      ──────────
        ╱               ╱⎤               ───────│             ╱╲
       ╱                 ⎦               value  │             ╱  ╲ 
      ╱             value jumps          drops  │             ╱    ╲
                    at a date           to zero              ╱      ╲
```

**How to quantify**: "What is the business value we lose for every week this is delayed?"
- Revenue potential per week
- Cost of manual work being replaced
- Regulatory fine risk per week
- Competitive window closing

---

### OKR Alignment Cascade

Connect every initiative to an Objective and Key Result:

```
Company OKR:
  O: Become the most trusted AI platform for enterprises
  KR1: Achieve SOC 2 Type II compliance by Q3
  KR2: Reduce hallucination rate to <2% on internal benchmarks
  KR3: Ship 3 enterprise customers on production plan

      ↓ Aligned to KR1
Team OKR:
  O: Complete security controls implementation
  KR1: All data flows documented and audited
  KR2: Pen test completed with 0 critical findings
  
      ↓ Aligned to team OKR
Backlog Priority:
  P0: Implement audit logging [KR1]
  P1: Complete pen test scope definition [KR2]
  P2: Encrypt data at rest [KR1]
```

**Rule**: If an item doesn't map to an OKR, question whether it should be done at all.

---

### Value vs. Risk Quadrant

Especially useful for AI and research-heavy programs:

```
HIGH │  Research Bets     │  Core Investments  │
     │  (Explore; time-   │  (Prioritize;      │
VALUE│   box carefully)   │   highest value)   │
     │────────────────────┼────────────────────│
     │  Low-Priority /    │  Risk Mitigation   │
LOW  │  Backlog           │  (Do to reduce     │
     │                    │   failure risk)    │
     └────────────────────┴────────────────────┘
              LOW                HIGH
                        RISK
```

---

## AI Program Priority Considerations

AI programs have unique prioritization challenges that general frameworks don't fully address.

### 1. Research Uncertainty

Research work has inherently unpredictable timelines. Account for this by:
- **Time-boxing** research tasks (2–4 weeks max before checkpoint)
- Using **probability distributions** rather than point estimates for research timelines
- Setting explicit **go/no-go criteria** before starting expensive experiments

### 2. Quality vs. Velocity Tradeoff

| Decision | Trade-off |
| :--- | :--- |
| Ship faster with worse model quality | Risk: user trust, brand damage |
| Wait for better model | Risk: competitor ships first, delay costs |
| A/B test on small % | Best of both; adds engineering complexity |

**TPM tool**: Define the **minimum acceptable quality threshold** before project start. Below this line, never ship.

### 3. Model Quality Improvements vs. Infrastructure Reliability

| Work Type | Prioritize When... |
| :--- | :--- |
| Model quality improvements | Quality metrics are below threshold; competitive pressure |
| Infra reliability | Uptime SLA breached; latency P95 > target; incident frequency high |
| Safety work | Pre-launch; after red-team finding; new capability |
| Data quality | Eval scores declining; distribution shift detected |

**Rule of thumb**: Safety > Reliability > Quality > Features

### 4. Dataset Backlog Prioritization

Competing dataset requests from multiple teams:

| Signal | Weight |
| :--- | :--- |
| Impact on eval benchmark scores | High |
| Number of teams/models that benefit | High |
| Data quality (estimated) | High |
| Effort to collect/label | Medium |
| Time-sensitivity (training run scheduled) | Very High |

### 5. Safety Work vs. Feature Velocity

Safety work is often invisible when done well and catastrophic when skipped. Protect safety capacity:

- Allocate a **fixed percentage of sprint capacity** to safety (suggest: 10–20%)
- Safety work is always **P0** when it blocks a release
- Red-teaming sprints should be **scheduled**, not ad hoc

---

## Stakeholder Alignment Techniques

### Priority Poker

Anonymously reveal stakeholder rankings to surface disagreements without anchoring bias.

**Process**:
1. List 10–15 competing initiatives
2. Each stakeholder silently ranks them 1–10
3. Reveal simultaneously (using cards or a tool)
4. Discuss large discrepancies (>3 rank difference)
5. Repeat until convergence

### Forced Ranking

No ties allowed. Force stakeholders to make real trade-offs.

**Useful when**: Stakeholders want everything to be "P1" — forced ranking makes trade-offs real.

### Trade-Off Sliders

Show stakeholders a slider between competing values:

```
Quality ◄────────────────────────► Speed
Safety ◄────────────────────────► Features
Coverage ◄────────────────────────► Depth
```

Have each stakeholder set the slider independently; use gaps to drive discussion.

### The "If We Only Had Half the Capacity" Test

"If the team could only do half of what's planned this quarter, what would we keep?"

This forces ruthless prioritization and reveals true priorities vs. stated priorities.

---

## Anti-Patterns

### 1. HiPPO Effect (Highest Paid Person's Opinion)

Priority determined by who shouts loudest or has the most seniority, not by data or framework.

**Fix**: Make priority criteria explicit and public before decisions. Require data to override framework outputs.

### 2. Priority Inflation

Every request is "P0 critical." When everything is urgent, nothing is.

**Fix**: Hard limits per sprint/quarter (e.g., max 3 P0 items). P0 requires explicit justification.

### 3. Priority Debt

Deferred decisions accumulate. Low-priority items never get done or never get explicitly dropped, creating backlog bloat and cognitive overhead.

**Fix**: Regular backlog pruning. If an item hasn't been touched in 2 quarters, archive it.

### 4. Scope Creep via "While We're At It"

Small additions proposed during execution that collectively become a major scope expansion.

**Fix**: Log all additions to a "parking lot." Review at next prioritization session. Nothing enters current sprint without explicit trade-off (what comes out?).

### 5. Technical Debt Avoidance

Technical debt is consistently deprioritized because it doesn't have a visible user impact — until the system breaks.

**Fix**: Allocate a fixed percentage of capacity to tech debt (suggest: 20%). Track tech debt items in the same backlog with RICE scores.

### 6. Recency Bias

The most recently raised request gets highest priority regardless of actual value.

**Fix**: All new requests enter the backlog via the same scoring process, regardless of when they arrive.

---

## Priority Management Toolkit

### TPM Priority Stack

```
1. OKR alignment check (does this item map to any active OKR?)
       │
       ▼
2. Safety/compliance gate (is this legally or contractually required?)
       │
       ▼
3. RICE/WSJF scoring (quantify value vs. effort)
       │
       ▼
4. Effort-Impact matrix (visual sanity check)
       │
       ▼
5. Stakeholder alignment (forced ranking or priority poker)
       │
       ▼
6. Final prioritized backlog with explicit reasoning documented
```

### Sprint/Quarter Capacity Allocation

| Category | Suggested Allocation |
| :--- | :--- |
| Core roadmap features | 50–60% |
| Technical debt & reliability | 15–20% |
| Safety & compliance | 10–15% |
| Unplanned / incident response | 10% |
| Experimentation / research | 5–10% |

---

## Templates

### RICE Scoring Sheet

```markdown
| Initiative | Reach (users/mo) | Impact (1-10) | Confidence (%) | Effort (person-weeks) | RICE Score |
|:---|---:|---:|---:|---:|---:|
| [Item 1] | | | | | |
| [Item 2] | | | | | |
```

### MoSCoW Scope Table

```markdown
## Scope: [Release / Sprint / Quarter] [Date]

### Must Have
- [ ] [Item]: [Justification for Must]

### Should Have
- [ ] [Item]: [Value if included]

### Could Have
- [ ] [Item]: [Cut if time is short]

### Won't Have This Time
- [ ] [Item]: [Explicitly deferred to: Q3 / future]
```

### Backlog Grooming Checklist

```markdown
## Backlog Grooming Checklist

Pre-grooming:
- [ ] All items have descriptions and acceptance criteria
- [ ] All items have at least rough effort estimates
- [ ] New items from the last 2 weeks have been triaged

During grooming:
- [ ] RICE/ICE scores updated for top 20 items
- [ ] OKR alignment verified for any new P0/P1 items
- [ ] Items with no owner for >2 weeks are escalated or archived
- [ ] Safety/compliance items are identified and flagged

Post-grooming:
- [ ] Priority order agreed by all stakeholders
- [ ] Next sprint capacity allocated
- [ ] Items that won't be reached this quarter are archived with a note
- [ ] Parking lot reviewed and items either promoted or closed
```

---

## Further Reading

| Resource | Description |
| :--- | :--- |
| [RICE: Better Prioritization — Intercom](https://www.intercom.com/blog/rice-simple-prioritization-for-product-managers/) | Original RICE blog post |
| [Continuous Discovery Habits — Teresa Torres](https://www.producttalk.org/2021/05/continuous-discovery-habits/) | Jobs-to-be-Done + opportunity scoring |
| [Inspired — Marty Cagan](https://www.svpg.com/inspired-how-to-create-tech-products-customers-love/) | Product management fundamentals |
| [Competing Against Luck — Clayton Christensen](https://www.harpercollins.com/products/competing-against-luck-clayton-m-christensen) | Jobs-to-be-Done theory |
| [Shape Up — Basecamp](https://basecamp.com/shapeup) | Alternative to Scrum; appetite-based planning |
| [The Goal — Eliyahu Goldratt](https://www.amazon.com/Goal-Process-Ongoing-Improvement/dp/0884271951) | Theory of Constraints applied to delivery |
| [SAFe WSJF Guide](https://scaledagileframework.com/wsjf/) | Official WSJF documentation |
