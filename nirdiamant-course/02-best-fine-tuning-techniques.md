# Best Fine-Tuning Technique: LoRA / QLoRA (PEFT)

> Study note #2 of 6 · Nir Diamant GenAI course pack (agents-towards-production)
>
> **Headline claim:** For an individual developer, the best fine-tuning technique is **parameter-efficient fine-tuning with LoRA** — and **QLoRA (4-bit NF4 quantization + LoRA)** when all you have is a laptop GPU. Full fine-tuning is rarely justified. DPO is the upgrade you reach for once you have preference data.
>
> The course's own tutorial (`tutorials/fine-tuning-agents`) proves the claim: it fine-tunes a small open model with Hugging Face **TRL + PEFT on a laptop, with no API key and no paid service**, and evaluates it rigorously against a facts-in-the-prompt baseline. Training took ~1.7 minutes. Only **3.5% of the parameters** were trained.

---

## 1. Decision framework — fine-tuning vs RAG vs prompt engineering

The course is explicit about what fine-tuning can and cannot do: **fine-tuning changes behavior, style, output format, and efficiency — it never reliably injects facts.** Facts are injected by RAG. This is the single most important framing to internalize, and it is the course's RAG lesson restated from `RAG_Techniques` (RAG avoids costly, static fine-tuning that goes stale).

| Concern | Prompt engineering | RAG | Fine-tuning (LoRA/QLoRA) |
|---|---|---|---|
| Injecting specific, current facts | No — prompt is static; model guesses | **Yes — retrieval grounds every answer** | **No** — facts baked into weights go stale |
| Changing behavior / tone / persona | Weak, fragile, eats context | No effect | **Yes — this is its job** |
| Enforcing output format (JSON, SQL, style) | Verbose system prompts, still flaky | No effect | **Yes — reliable structured outputs** |
| Cost / latency per call | Token-heavy prompts | Retrieval latency; big model still generates | **Yes — smaller tuned model can replace a larger base model** |
| Domain compliance, jargon, hallucination reduction | About all it can do | Adds margin of safety | **Yes — internalizes domain rules** |
| Freshness after domain changes | Update prompt | Update index (cheap) | **Redo training (expensive, static)** |
| Data/effort required | Minutes | Indexing pipeline | Hours (data + GPU or patience on CPU) |
| Cost to run | Base API/setup | Base API + index infra | **One-time training, then cheaper serving** |

**When to choose what (senior-engineer heuristic):**

- **If it's a fact** → RAG (or put it in the prompt).
- **If it's a behavior** (tone, format, tool-use discipline, never-say-X) → fine-tuning.
- **If you're not sure** → prompt first, measure, then RAG, then fine-tune only the residual gap. Fine-tuning is the last lever, not the first.

**Why this matters in an interview:** firms routinely see candidates who "fine-tuned a model on their docs." The course's exact lesson — *fine-tuning never injects facts; RAG injects facts* — is the counter-argument. Saying this shows you understand the learning/knowledge boundary.

---

## 2. Why LoRA/QLoRA is the best technique

### 2.1 The problem with full fine-tuning

Full fine-tuning updates **every weight** of the base model. For a 7B model in 32-bit that means ~28 GB of optimizer + gradient state (AdamW keeps 2 extra copies per parameter). On a laptop GPU this simply does not fit, and even when it fits, you are re-learning what the base model already knows — massive compute and storage cost for behavior that is usually a narrow delta.

### 2.2 LoRA: Low-Rank Adaptation, the math intuition

Instead of updating `W` (shape `d × d`) directly, LoRA freezes the base weights and learns a **low-rank update**:

```text
W' = W + ΔW,   where ΔW = B · A
```

- `A` is `r × d`, `B` is `d × r`, with **rank `r` ≪ d** (typically 8–64).
- The update `ΔW` is low-rank: instead of `d × d` trainable parameters you train only `(d × r) + (r × d) = 2·d·r` per layer.
- **No full-gradient updates**: gradients flow only into `A` and `B`; the base model is frozen (no optimizer state for 96%+ of parameters).
- During inference `B·A` can be **merged into `W`** (`W' = W + BA`) so there is **zero inference latency overhead** — this is the trick that makes LoRA production-safe.

The course's tutorial quantifies it: on SmolLM2-135M it reports `trainable params: 4,884,480 || all params: 139,399,488 || trainable%: 3.5` — i.e. **3.5% trainable**, trained on a laptop in **1.7 minutes**.

### 2.3 QLoRA: the laptop-GPU variant

QLoRA = **4-bit NF4 quantization of the frozen base model** + LoRA adapters trained on top:

- Base weights quantized to **4-bit NormalFloat (NF4)** → ~4× memory reduction (a 7B model fits in ~4–5 GB of VRAM alongside activations).
- Adapters are kept in higher precision (16-bit compute) so training quality is preserved.
- Combine with **paged optimizers** (e.g. `paged_adamw_8bit`) so optimizer states page to CPU RAM when VRAM spikes.
- Standard result: **90%+ of full fine-tuning quality at a fraction of the cost** — the course's claim that parameter-efficient tuning captures most of the benefit is supported by the community benchmark literature (QLoRA paper: 99.3% of ChatGPT-level performance on Vicuna bench with 24 GB GPU for a 65B model).

### 2.4 Why this is "the best" for an individual developer

| Criterion | Full FT | LoRA | QLoRA |
|---|---|---|---|
| VRAM for 7B model | ~28 GB + | ~16 GB | **~4–6 GB (laptop GPU)** |
| Trainable params | 100% | ~0.1–1% | ~0.1–1% |
| Time to train on laptop | Days/never | Minutes–hours | Minutes–hours |
| Adapter file size | Full model | **~10–100 MB** | **~10–100 MB** |
| Quality for behavior change | 100% reference | ≥90% | ≥90% |
| Risk | Catastrophic forgetting | Low | Low |

**DPO is the upgrade, not the alternative.** When you have **preference data** (paired "chosen vs rejected" responses), Direct Preference Optimization (TRL `DPOTrainer`) aligns the model to human preferences on top of the same LoRA setup. SFT teaches the model *what to say*; DPO teaches it *which of two outputs is better* and can be stacked on a LoRA-SFT checkpoint.

---

## 3. Data preparation

### 3.1 The course's format: chat JSONL

TRL's `SFTTrainer` (and hosted SFT services) expect **UTF-8 JSONL**, one example per line, in chat format:

```jsonl
{"messages": [
  {"role": "system", "content": "You are a knowledgeable banking assistant focused on providing accurate, compliant information."},
  {"role": "user", "content": "Can you explain savings?"},
  {"role": "assistant", "content": "Our savings accounts include Regular (0.5% APY), High-Yield (1.5% APY with $10,000 minimum), and Goal-Based savings with customizable targets."}
]}
```

- Roles: `system`, `user`, `assistant`.
- The prompt = system + user messages; the **completion = the assistant reply only**. TRL computes the loss **only on the assistant reply**, so the model spends its capacity on answers, not on memorizing your question templates.

### 3.2 Quality over quantity (the course's emphasis)

- **At least ~10 examples per behavior** you want to teach; for a real task target **500–1000+ high-quality examples** (the tutorial demonstrates with a few hundred generated examples — 172 train / 44 validation).
- **Vary phrasing** (6+ question phrasings per topic) but keep style and format *consistent* — the model learns both the style and the information.
- **Dedup**: duplicates bias the model, cause overfitting, and waste your budget.
- **No sensitive info, no contradictions, no inconsistent styles** — the course lists these as the top data pitfalls.

### 3.3 Build the eval set FIRST (non-negotiable discipline)

The course does this explicitly and it is the professional practice:

1. **Split 80/20 train/validation** — but beware: a *random* split of templated data mostly repeats training templates in validation.
2. **Write a small held-out test set with *new phrasings*** — questions worded differently from every training template, each with a **reference answer written from the knowledge base and a list of facts it must contain** (e.g. `facts: ["1.5% APY", "$10,000"]`).
3. Keep a couple of **"seen" phrasings as a control** so you can tell "memorized template" from "understood behavior."
4. The course even passes these to the trainer as a second eval set (`eval_dataset={"validation": ..., "new_phrasings": ...}`).

### 3.4 Template matching

Use the **base model's own chat template**. TRL applies the model's `tokenizer.chat_template` automatically when you train on prompt/completion pairs; deviating from it is a first-class failure mode (see Pitfalls).

---

## 4. Training walkthrough (QLoRA with TRL SFTTrainer + PEFT)

This mirrors the course's `tutorials/fine-tuning-agents` recipe (LoRA on a small open model, TRL + PEFT, laptop, no API key), generalized to QLoRA 4-bit for a laptop GPU and to a larger open model like `Qwen/Qwen2.5-7B-Instruct`:

```python
"""QLoRA fine-tuning (4-bit NF4 + LoRA) with TRL SFTTrainer + PEFT.
Runs on a laptop GPU (~6-8 GB VRAM) with no API key."""
import json
from datasets import load_dataset, Dataset
from transformers import (
    AutoModelForCausalLM, AutoTokenizer, BitsAndBytesConfig, TrainingArguments,
)
from peft import LoraConfig, get_peft_model
from trl import SFTConfig, SFTTrainer

MODEL_ID = "Qwen/Qwen2.5-7B-Instruct"   # or SmolLM2 / Llama-3.2-3B for tiny budgets

# 1) Load the base model in 4-bit NF4 (QLoRA's memory trick)
bnb_config = BitsAndBytesConfig(
    load_in_4bit=True,
    bnb_4bit_quant_type="nf4",           # NormalFloat4: optimal for LLM weights
    bnb_4bit_compute_dtype="float16",    # compute in fp16, storage stays 4-bit
    bnb_4bit_use_double_quant=True,      # double quantization: extra ~0.4 bits saved
)
model = AutoModelForCausalLM.from_pretrained(MODEL_ID, quantization_config=bnb_config,
                                             device_map="auto", attn_implementation="sdpa")
tokenizer = AutoTokenizer.from_pretrained(MODEL_ID)

# 2) LoRA config: adapters on all linear layers, rank r, alpha, dropout
lora_config = LoraConfig(
    r=16, lora_alpha=32, lora_dropout=0.05,
    target_modules="all-linear",         # attention + MLP; MQA modules for Llama/Qwen
    task_type="CAUSAL_LM",
)

# 3) Data: chat JSONL -> prompt (system+user) / completion (assistant only)
def to_prompt_completion(ex):
    return {"prompt": ex["messages"][:-1], "completion": ex["messages"][-1:]}
raw = load_dataset("json", data_files={"train": "train.jsonl", "validation": "val.jsonl"})
train_ds = raw["train"].map(to_prompt_completion, remove_columns=["messages"])
val_ds   = raw["validation"].map(to_prompt_completion, remove_columns=["messages"])

# 4) SFTTrainer + training args (course defaults: lr 5e-4 cosine, 3 epochs, warmup)
training_args = SFTConfig(
    output_dir="qlora-checkpoints",
    num_train_epochs=3,
    per_device_train_batch_size=4,
    learning_rate=5e-4,                  # LoRA tolerates ~10x full-FT learning rates
    lr_scheduler_type="cosine",
    warmup_steps=10,
    max_length=1024,
    eval_strategy="steps",
    eval_steps=50,
    eval_on_start=True,                  # course trick: record pre-training losses as baseline
    gradient_checkpointing=True,         # trade compute for VRAM
    optim="paged_adamw_8bit",            # QLoRA paged optimizer: survive VRAM spikes
    logging_steps=10, seed=42, report_to="none",
)
trainer = SFTTrainer(
    model=model, args=training_args,
    train_dataset=train_ds, eval_dataset={"validation": val_ds},
    processing_class=tokenizer, peft_config=lora_config,
)
trainer.train()
trainer.save_model("qlora-adapter")      # tiny adapter (~10-100 MB), base model untouched
```

- **Loss target**: only assistant completions (TRL default for SFT).
- **Unsloth** — one-line mention: if you want the same LoRA/QLoRA run 2–5× faster with less VRAM on consumer GPUs, swap the model load for `from unsloth import FastLanguageModel`; the TRL path stays otherwise identical.
- **Outgrew the laptop?** The course's `tutorials/runpod-gpu-deploy` covers the exact scaling path: containerize the model + handler and deploy as a **RunPod serverless GPU endpoint** (multi-worker, auto-scaling), keeping the same code that ran locally.

---

## 5. Evaluation — the course's discipline

The course evaluates, and so should you. Its structure is the gold standard:

### 5.1 Score against a facts-in-the-prompt baseline

- **Baseline**: the *base* model, prompted with the needed facts inline (RAG-style). This is the counterfactual: "what does the model already achieve given the same facts, just differently prompted?"
- **Condition**: the fine-tuned model answering the same questions *without* facts in the prompt.
- **Metric**: per-question **fact coverage** (does the answer contain every `facts` item from the reference?) + **format compliance** (right tone/layout), on the **held-out, new-phrasing set**.
- If the tuned model does not beat the facts-in-the-prompt baseline, your fine-tune bought nothing — kill or redo it. The course records exactly this with **`eval_on_start=True`**, so the first logged row *is* the baseline (e.g. validation token acc 0.416 → 0.978 after training).

### 5.2 Read the loss curves like the course does

The tutorial trains with two eval sets and inspects the curves:

| step | epoch | validation loss | validation token acc | new-phrasing loss | new-phrasing acc |
|---:|---:|---:|---:|---:|---:|
| 0 (baseline) | 0.0 | 3.06 | 0.42 | 2.76 | 0.43 |
| 33 | 1.5 | 0.07 | 0.98 | 2.20 | 0.61 |
| 66 | 3.0 | 0.05 | 0.98 | 2.36 | 0.61 |

- **Validation (random split) loss → ~0.05, accuracy → ~0.98**: the model reproduces the training templates almost word-for-word.
- **New-phrasing loss plateaus at ~2.3 with acc ~0.61**: it *generalizes* decently to unseen wording but far below memorization — an honest picture of what a small SFT dataset bought.
- **Lesson**: a random validation split flatters you; always also evaluate on *new phrasings* you never trained on, and never report numbers computed on training data.

### 5.3 Avoid eval leakage & hold out correctly

- Validate JSONL before training (malformed rows surface later as silent loss spikes).
- Hold out 10–20%; keep references and facts lists separate from training rows.
- Sanity-check with a couple of *seen phrasings* as controls.

### 5.4 DPO for preference alignment

- With paired preference data (`{"chosen": ..., "rejected": ...}` or chat-format pairs), TRL's **`DPOTrainer`** runs on the same LoRA adapter: SFT first for competence, then DPO to enforce "the preferred answer style," e.g. rejecting refusals or ungrounded claims.

---

## 6. Integration into an agent

### 6.1 Serve the adapter

Because the base model is untouched, you load the **tiny adapter** on top at inference:

```python
from peft import PeftModel
from transformers import AutoModelForCausalLM, AutoTokenizer, pipeline

base = AutoModelForCausalLM.from_pretrained("Qwen/Qwen2.5-7B-Instruct", device_map="auto")
model = PeftModel.from_pretrained(base, "qlora-adapter")   # merges/overlays B·A
chat = pipeline("text-generation", model=model, tokenizer=tokenizer)
# optional: model = model.merge_and_unload()  -> merge LoRA weights, zero overhead

def answer(question: str) -> str:
    out = chat([{"role": "user", "content": question}], max_new_tokens=256)
    return out[0]["generated_text"][-1]["content"]
```

### 6.2 Plug into agent workflows

- Use the tuned model as the **LLM node inside the agent graph** (the course uses LangGraph) — the node that produces domain-compliant, format-locked responses.
- Keep the **RAG path in the graph for facts**; the tuned model handles style/behavior, so the two levers compose instead of fighting.
- **Deployment**: containerize and push to a **RunPod serverless endpoint** (`tutorials/runpod-gpu-deploy`) when GPU demand outgrows the laptop; the adapter file is small enough to ship/version trivially and swap per tenant.

---

## 7. Pitfalls

| Pitfall | Symptom | Fix |
|---|---|---|
| **Catastrophic forgetting** | Tuned on chat style → loses generic ability/coherence | LoRA alone (frozen base) already mitigates; keep rank small, few epochs, add general-dialogue examples, eval general abilities too |
| **Overfitting small data** | Validation loss ~0 but new phrasings fail; memorizes templates | More diverse phrasing; smaller `r`; earlier stopping; the course's loss-curve check |
| **Template mismatch** | Adapter trains but generation degrades or follows wrong format | Always let TRL use the base model's `chat_template`; never hand-roll prompt text at inference |
| **Eval leakage** | Validation ≈ train because random split repeats templates; inflated numbers | `eval_on_start` baseline + dedicated new-phrasing held-out set; never evaluate on training data |
| **VRAM blowups on laptop** | OOM mid-training | QLoRA 4-bit NF4, `paged_adamw_8bit`, `gradient_checkpointing=True`, smaller `max_length`/batch |
| **Trying to inject facts** | Model confidently wrong on the fine-tuned "knowledge" | Wrong tool: RAG injects facts; fine-tuning encodes behavior |
| **Training on wrong loss target** | Model wastes capacity on reproducing your questions/system prompts | Split prompt/completion; loss on assistant reply only |
| **Unvalidated data** | Quiet degradation, weird generations | `validate_jsonl` before training (the tutorial does) |

---

## 8. Interview corner

**Q: LoRA vs QLoRA vs full fine-tuning?**
A: Same goal, different cost. Full FT updates all weights — best quality ceiling but ~28 GB VRAM for 7B plus catastrophic-forgetting risk. LoRA freezes the base and learns a low-rank update `W' = W + BA` (rank r), training only ~0.1–1% of parameters; it gets 90%+ of the benefit with a cheap, portable adapter. QLoRA = LoRA on a **4-bit NF4-quantized** base, cutting memory ~4× so a 7B fits a laptop GPU. Choice rule: full FT only when you have big data, big GPUs, and need the last few points; LoRA by default; QLoRA when memory-bound — the course itself uses LoRA on a laptop with no API key.

**Q: What rank should you pick?**
A: Start `r=16` (course default), `alpha` twice rank (32), dropout ~0.05. Rule of thumb: small ranks (8–16) capture narrow style/format changes with least forgetting; rank 32–64+ for larger task shifts. Verify empirically — if new-phrasing eval plateaus, raising `r` rarely fixes a data problem; data diversity does. Rank only changes the adapter size (≈ `2·r·d` per layer), so 16 is cheap insurance.

**Q: Why not just fine-tune with your documents?**
A: The course's exact lesson: **fine-tuning changes behavior, style, format, efficiency — it does not reliably inject facts.** Weights are a static, opaque store: facts go stale, overlap/contradictions surface as hallucinations, and every doc update forces an expensive retrain. RAG injects facts at query time — fresh, auditable, no retraining. So: documents → RAG index; you fine-tune for *how the agent behaves* (tone, JSON output, compliance phrasing), never as a knowledge base.

**Q: DPO vs SFT?**
A: SFT (TRL `SFTTrainer`) teaches the model to imitate good answers — *what to say*; it needs only demonstrations. DPO (TRL `DPOTrainer`) optimizes directly against paired preference data (chosen vs rejected) — *which answer is better* — with a lightweight closed-form loss (no reward model), and is the standard upgrade for alignment/critique behavior. Typical recipe: SFT first for competence, then DPO on LoRA for preference-aligned style; both run PEFT-style on top of the same adapter.

**Q: How do you know it worked?**
A: Never the loss on training data. The course's discipline: (1) hold out 20% and additionally write **new-phrasing test questions** with reference facts; (2) score the tuned model against a **facts-in-the-prompt baseline** — same questions, base model, facts inline; (3) measure fact coverage + format compliance, not just token loss; (4) look at the curve: validation near zero but new-phrasing higher tells you the model memorized templates rather than generalizing. If tuned ≤ baseline, it didn't work — go back to data or prompt design.

---

## 9. Sources

Course: **Nir Diamant, "Agents Towards Production"** (`github.com/NirDiamant/agents-towards-production`)

- `tutorials/fine-tuning-agents/fine_tuning_agents_guide.ipynb` — the primary source: SFT with **LoRA** on a small open model (`HuggingFaceTB/SmolLM2-135M-Instruct`) using Hugging Face **TRL (`SFTConfig`/`SFTTrainer`) + PEFT (`LoraConfig`)**, running **locally with no API key** (laptop CPU in minutes; CUDA/MPS when available). Contains the chat-JSONL data format, 80/20 split, quality-over-quantity data rules, `eval_on_start` baseline, held-out **new-phrasing test set** with KB fact lists, and the loss-curve analysis used in this note.
- `tutorials/runpod-gpu-deploy` — containerization + **RunPod serverless GPU deployment** for when you outgrow the laptop (same notebook dependencies: agent + model as an endpoint).
- `RAG_Techniques` (course repo) — **RAG vs fine-tuning**: RAG injects facts and avoids costly, static fine-tuning that goes stale (used for Section 1).

Supporting (not course material): the QLoRA paper (Dettmers et al.), LoRA paper (Hu et al.), TRL/PEFT docs for `DPOTrainer` and `BitsAndBytesConfig` details.

---

## Study checklist (5 items)

- [ ] I can explain why fine-tuning **never injects facts** and why documents belong in a **RAG index**, then behavior/format goes to fine-tuning (course's RAG lesson).
- [ ] I can derive `W' = W + BA` and explain what rank `r`, alpha, and "3.5% trainable for 139M params" mean, and why QLoRA's 4-bit NF4 makes a 7B fit a laptop GPU.
- [ ] I can state the data rules: chat-JSONL, loss on assistant reply only, 500–1000+ deduped diverse examples, eval set written **first**, template = the base model's chat template.
- [ ] I can run and explain the TRL `SFTTrainer` + PEFT recipe (from Section 4) and name `gradient_checkpointing`, `paged_adamw_8bit`, and Unsloth as memory/speed levers.
- [ ] I can describe the evaluation protocol: `eval_on_start` baseline vs **facts-in-the-prompt baseline**, new-phrasing held-out set vs random validation split, fact-coverage + format metrics, and the DPO upgrade path — then "how do you know it worked?" with the loss-curve story.
