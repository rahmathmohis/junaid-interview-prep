# Best Fine-Tuning Techniques: TOP 3 — LoRA, QLoRA, DPO

> Study note #2 of 6 · Nir Diamant GenAI course pack (agents-towards-production) · upgraded to **TOP 3 ranked techniques**
>
> **Headline claim (#1):** For an individual developer, the best fine-tuning technique is **parameter-efficient fine-tuning with LoRA** — and **QLoRA (4-bit NF4 quantization + LoRA)** when all you have is a laptop GPU. Full fine-tuning is rarely justified. DPO is the upgrade you reach for once you have preference data. The top three, ranked: **#1 LoRA → #2 QLoRA → #3 DPO**.
>
> The course's own tutorial (`tutorials/fine-tuning-agents`) proves the claim: it fine-tunes a small open model with Hugging Face **TRL + PEFT on a laptop, with no API key and no paid service**, and evaluates it rigorously against a facts-in-the-prompt baseline. Training took ~1.7 minutes. Only **3.5% of the parameters** were trained.

---

## Top 3 at a glance

| Rank | Technique | One-line why | Pick it when | Cost / latency | Course source |
|---|---|---|---|---|---|
| **#1** | **LoRA** — SFT with TRL `SFTTrainer` + PEFT `LoraConfig` | Freeze the base, learn a low-rank `ΔW=B·A`; 3.5% trainable params, mergeable adapter, zero inference overhead | You have ≥100–1000 demonstrations and want new behaviour / tone / format and the model fits your GPU (or you use a small model on CPU) | Minutes (~4.2 min on CPU for 135M in our run); serving cost = base model | `agents-towards-production/tutorials/fine-tuning-agents/fine_tuning_agents_guide.ipynb` |
| **#2** | **QLoRA** — LoRA on a 4-bit NF4 base (+ double-quant + paged optimizer) | Same adapter recipe, ~3.5–4× less weight memory: a 7B trains in ~4–5 GB of state, a 70B in ~40 GB | The base does not fit in fp16 on your GPU (7B on 8–12 GB, 13B–70B on one card) | Memory ↓↓, step time ~20–30% slower (de-quantisation); merge needs a 16-bit reload | Same tutorial (LoRA path); 4-bit is the memory switch on top. QLoRA paper + `bitsandbytes`/PEFT docs for the recipe |
| **#3** | **DPO** — preference alignment with TRL `DPOTrainer`, applied *after* SFT | Optimises *which of two answers is better* (right vs wrong fact, on- vs off-brand) with a closed-form loss — no reward model, no RL | You already follow the task but sometimes rank wrong/off-brand answers first, and you have chosen-vs-rejected pairs | ~1.3 min on CPU for 48 pairs (24 steps); needs the SFT model as reference | Course tutorial = the SFT stage DPO builds on; DPO paper + TRL docs for the trainer |

Course grounding: `tutorials/fine-tuning-agents` (LoRA SFT, TRL + PEFT, no API key, `eval_on_start`, held-out new-phrasing set, facts-in-the-prompt baseline), `tutorials/runpod-gpu-deploy` (scale-out), and the RAG-vs-fine-tuning lesson from `RAG_Techniques`. The course tutorial implements #1; **#2 and #3 are the standard upgrades documented in the QLoRA/DPO papers and the PEFT/TRL docs** — we implement and measure both in the notebook.

> **Run it yourself** — the sibling notebook [02-best-fine-tuning-techniques.ipynb](02-best-fine-tuning-techniques.ipynb) runs **all three techniques** on one scenario (Acme Snacks brand-voice policy bot, SmolLM2-135M, CPU-only, no paid key) and prints a measured 3-way table. Put your Snowflake PAT in the ONE shared `.env` (see `.env.example`: `LLM_API_KEY`, model = `LLM_MODEL`); it is only used for an optional "teacher" that paraphrases eval questions — without a valid PAT a labelled mock runs and training is unaffected.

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

## 2. #1 deep dive — why LoRA (with QLoRA as its memory switch) is the best default

### 2.1 The problem with full fine-tuning

Full fine-tuning updates **every weight** of the base model. For a 7B model, ~28 GB is just the fp32 *weights*; with mixed precision plus AdamW (fp16 weights+grads 4 B, fp32 master copy 4 B, two Adam moments 8 B = **~16 bytes/param**) the training state is **~108 GB** (the notebook's memory-math cell, activations excluded). On a laptop GPU this simply does not fit, and even when it fits, you are re-learning what the base model already knows — massive compute and storage cost for behavior that is usually a narrow delta.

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

## 4. Training walkthrough (#1 LoRA with TRL SFTTrainer + PEFT, with the #2 QLoRA switches)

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

## 8. #2 deep dive — QLoRA (4-bit NF4 + double quantisation + paged optimizers)

### 8.1 Intuition
LoRA already removes optimizer state for 96%+ of parameters, but the **frozen base still sits in memory in 16 bit** (14 GB for a 7B). QLoRA shrinks *that* by storing the frozen base in **4 bits**, de-quantising block-by-block to bf16 only for each matmul, while the (small) adapter trains in higher precision. Gradients flow through the de-quantised weights into the adapter, which learns to compensate for the small quantisation noise.

### 8.2 How it works, step by step
1. **NF4 (NormalFloat-4)** — 16 code values placed at the quantiles of a standard normal; LLM weights are roughly bell-shaped, so NF4 wastes fewer levels than uniform int4.
2. **Blockwise absmax** — weights are cut into blocks of 64; each block is divided by its absolute maximum (stored as a scale) so values land in [-1, 1], then snapped to the nearest NF4 level (4 bits).
3. **Double quantisation** — the per-block fp32 scales (0.5 bit/param) are themselves quantised to 8 bit in groups of 256: **4.5 → ~4.13 bits/param** (saves ~0.4 GB on a 7B).
4. **Paged optimizers** (`paged_adamw_8bit`) — optimizer state lives in unified memory and pages to CPU RAM when the GPU spikes (long sequences), preventing OOM.
5. Train the LoRA adapter exactly as in #1 (`gradient_checkpointing=True`, bf16 compute). Embeddings / `lm_head` stay in fp16 (not quantised).

Memory math from the notebook (weights at each precision, GB; training state = base + 16 B per adapter param, **activations excluded**):

| Model | fp16 | int8 | NF4 | NF4+DQ | Adapter r=16 | Full FT | LoRA | QLoRA |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| SmolLM2-135M | 0.27 | 0.16 | 0.12 | 0.11 | 4,884,480 params | 2.2 | 0.3 | 0.2 |
| Llama-style 7B | 13.5 | 7.0 | 4.2 | 3.9 | 39,976,960 | 107.8 | 14.1 | **4.5** |
| Llama-style 70B | 141.1 | 71.1 | 40.4 | 37.2 | 207,093,760 | 1,128.8 | 144.4 | **40.5** |

### 8.3 Runnable sketch (real 4-bit; needs CUDA + `bitsandbytes`)
```python
import torch
from transformers import AutoModelForCausalLM, AutoTokenizer, BitsAndBytesConfig
from peft import LoraConfig
from trl import SFTConfig, SFTTrainer

MODEL_ID = "Qwen/Qwen2.5-7B-Instruct"     # or HuggingFaceTB/SmolLM2-135M-Instruct for a smoke test
bnb = BitsAndBytesConfig(
    load_in_4bit=True,
    bnb_4bit_quant_type="nf4",             # NormalFloat-4 levels
    bnb_4bit_use_double_quant=True,        # quantise the block scales too (~0.37 bit/param saved)
    bnb_4bit_compute_dtype=torch.bfloat16, # de-quantise to bf16 for each matmul
)
model = AutoModelForCausalLM.from_pretrained(MODEL_ID, quantization_config=bnb, device_map="auto")
tok = AutoTokenizer.from_pretrained(MODEL_ID)

lora = LoraConfig(r=16, lora_alpha=32, lora_dropout=0.05,
                  target_modules="all-linear", task_type="CAUSAL_LM")
args = SFTConfig(
    output_dir="qlora-out", num_train_epochs=3, per_device_train_batch_size=4,
    learning_rate=2e-4,                    # common QLoRA start (paper: 1e-4..2e-4)
    optim="paged_adamw_8bit",              # the paged optimizer
    gradient_checkpointing=True, bf16=True, max_length=1024, report_to=[],
)
trainer = SFTTrainer(model=model, args=args, train_dataset=train_ds,   # chat-format dataset from section 3
                     processing_class=tok, peft_config=lora)
trainer.train()
trainer.save_model("qlora-adapter")        # same tiny adapter as LoRA; merge into a 16-bit reload, not the 4-bit model
```
**What the notebook does on a CPU box (clearly labelled SIMULATED):** no `bitsandbytes`/CUDA, so it (a) prints this exact config, (b) runs the memory math above, and (c) applies **its own NF4 + double-quant quantise→dequantise** to every linear layer of SmolLM2-135M (mean relative weight error **9.4%**; storage stays fp32 so *no memory is saved*, only the numerics are 4-bit) and runs the same LoRA SFT on that degraded base. When CUDA + `bitsandbytes` exist, the same cell runs the real path above automatically.

### 8.4 Pitfalls
- **Small models suffer more**: in our simulation the NF4 base raised the pre-training eval loss from 4.38 → 4.65 and the final held-out combined score was **0.37 vs 0.58 for plain LoRA**. A 135M model has little redundancy to absorb 4-bit noise; the paper's "no loss" result is for 7B–65B models. Don't judge QLoRA on a toy model — use it where memory forces you.
- **Merging**: you cannot add `B·A` into 4-bit weights exactly; reload the base in 16-bit and merge, or serve the adapter on the 4-bit base.
- Without a GPU `bitsandbytes` gives no benefit; a `compute_dtype` mismatched with the training precision causes silent slowdowns; keep `max_length` modest (activations, not weights, then dominate).

### 8.5 Evaluation
Same held-out new-phrasing protocol as #1, on the *same* eval set with the same scorer; compare (a) the pre-training eval loss of the quantised vs fp base (the cost of quantisation before any training), (b) post-training held-out fact/format scores, (c) measured peak GPU memory (`torch.cuda.max_memory_allocated()`) — the one number our CPU run can only estimate.

---

## 9. #3 deep dive — DPO (Direct Preference Optimization), applied after SFT

### 9.1 Intuition
SFT shows the model *what to say* but never *what not to say*. DPO adds contrast. Given `(prompt, chosen, rejected)` it minimises

`L = −log σ( β · [ (log π(chosen) − log π_ref(chosen)) − (log π(rejected) − log π_ref(rejected)) ] )`

where `π` is the policy being trained, `π_ref` a frozen **reference** (the SFT model) and `β` (typically 0.1) controls how far it may drift. The bracket is the **implicit reward margin**. It is supervised-style learning — no reward model, no sampling loop, no PPO.

### 9.2 How it works, step by step
1. Do SFT first (#1/#2) so the model already follows the task and format.
2. **Merge the SFT adapter** into the base — this merged model is the reference. (Training DPO directly on the SFT adapter would make the reference the raw base.)
3. Build preference pairs: `prompt`, `chosen` = on-brand correct answer, `rejected` = wrong-fact or off-brand answer (best: the model's *own* bad samples judged by a human/LLM).
4. Attach a **new LoRA adapter** to the merged model and pass `ref_model=None` — TRL gets reference log-probs by *disabling the adapter*, so no second model copy is held.
5. Train a few dozen steps at a modest LR; measure preference accuracy, margin and — crucially — regenerate answers to check you did not regress.

### 9.3 Runnable sketch (what the notebook runs on CPU)
```python
from datasets import Dataset
from peft import LoraConfig, PeftModel
from transformers import AutoModelForCausalLM, AutoTokenizer
from trl import DPOConfig, DPOTrainer

BASE = "HuggingFaceTB/SmolLM2-135M-Instruct"
tok = AutoTokenizer.from_pretrained(BASE)
# 1) reference = SFT model: reload base, load the SFT adapter, merge
sft = PeftModel.from_pretrained(AutoModelForCausalLM.from_pretrained(BASE), "acme-policy-adapter").merge_and_unload()

# 2) conversational preference rows (TRL applies the chat template for you)
rows = [{"prompt":   [{"role": "user", "content": "Can I return my order?"}],
         "chosen":   [{"role": "assistant", "content": "**Answer:** ... within 30 days ... **Source:** RET-1"}],
         "rejected": [{"role": "assistant", "content": "**Answer:** Returns are accepted within 90 days, even if opened. ..."}]}]
train = Dataset.from_list(rows * 12)                  # notebook: 48 deterministic pairs

cfg = DPOConfig(output_dir="dpo-out", beta=0.1, learning_rate=1e-4, num_train_epochs=2,
                per_device_train_batch_size=4, max_length=256, lr_scheduler_type="cosine",
                warmup_steps=0.1, report_to=[], fp16=False, bf16=False, save_strategy="no")
trainer = DPOTrainer(model=sft, ref_model=None, args=cfg, train_dataset=train, processing_class=tok,
                     peft_config=LoraConfig(r=16, lora_alpha=32, target_modules="all-linear",
                                            task_type="CAUSAL_LM"))
trainer.train()

# 3) measure: preference accuracy = share of pairs with logp(chosen) > logp(rejected)
def seq_logp(model, question, completion): ...        # sum log-probs of completion tokens (notebook 8.2)
```

### 9.4 Pitfalls
- **Reference mismatch** — the wrong reference (raw base instead of the SFT model) makes the margin meaningless. Merge SFT first.
- **Over-optimisation** — DPO can lower the log-prob of *both* answers; with a too-high LR / too-low `β` fluency drops. **In our run** the reward margin rose from 0 to 3.2 and the log-prob margin from 75.9 → 108.0, but generated held-out quality *fell* (combined 0.58 → 0.49; fact 0.32 → 0.23, format 0.83 → 0.74) — the classic "ranking improved, generations degraded" signal that says: lower the LR, raise `β`, add more/better pairs, or stop earlier.
- **Saturated accuracy** — SFT already reaches 1.00 preference accuracy on our held-out pairs (untouched base: 0.00), so DPO's effect shows in the *margin* and reward margin, not accuracy. Report margins.
- **Synthetic rejecteds** teach "avoid these mistakes", not "avoid the model's real mistakes" — mine real bad samples in production. Pairs where chosen and rejected differ in length/style teach length bias.
- Template mismatch (use the same chat template as SFT) and running DPO without SFT first.

### 9.5 Evaluation
Held-out **preference accuracy** (`logp(chosen) > logp(rejected)`), mean **log-prob margin**, **implicit reward margin** vs the SFT reference (an adapter-off sanity check must give ~0), plus the end-to-end generated-answer fact / format / wrong-fact scores before vs after — never trust the DPO loss alone.

---

## 10. Which of the three should I use?

| Situation | Pick | Why |
|---|---|---|
| You have demonstrations and want new behaviour / tone / output format; model fits your hardware | **#1 LoRA** | Cheapest reliable behaviour change; tiny mergeable adapter |
| Base model does not fit in fp16 (7B on 8–12 GB, 70B on one 48 GB card) | **#2 QLoRA** | NF4 + double-quant cuts weights ~3.5–4×; quality ≈ LoRA at 7B+ (see small-model caveat) |
| Model follows the format but sometimes picks wrong/off-brand answers; you have pairs | **#3 DPO** (after SFT) | Optimises answer ordering directly; far fewer rows than SFT |
| You need current/changing facts | **RAG, not fine-tuning** | Weights go stale |
| Tiny data, no GPU | #1 on a small model | The whole notebook runs on a CPU laptop |
| Production pipeline | **(#1 or #2) → #3** | SFT for competence, DPO for polish; QLoRA is a memory choice under either |

## 11. Measured 3-way comparison (notebook run: CPU, SmolLM2-135M-Instruct, 30 held-out new-phrasing questions, seed 42)

| | #1 LoRA | #2 QLoRA (*simulated NF4*) | #3 DPO (after SFT) |
|---|---|---|---|
| Trainable params | 4,884,480 (3.5%) | 4,884,480 (3.5%) | 4,884,480 (3.5%) |
| Est. train memory @135M / @7B (GB, no activations) | 0.35 / 14.1 | 0.19 / 4.5 | 0.35 / 14.1 |
| Data needed | 120 SFT rows | 120 SFT rows | 48 preference pairs (+ SFT first) |
| Training time observed (CPU) | 253 s | 255 s (simulation is not faster) | 79 s |
| Held-out facts before → after | 0.03 → 0.32 | 0.03 → 0.22 | 0.32 → 0.23 |
| Held-out format before → after | 0.00 → 0.83 | 0.00 → 0.52 | 0.83 → 0.74 |
| Combined before → after | 0.01 → 0.58 | 0.01 → 0.37 | 0.58 → 0.49 |
| Preference accuracy / log-prob margin | 0.00 → 1.00 / −101 → 76 | 0.00 → 1.00 / −101 → 75 | 1.00 → 1.00 / 76 → 108 |

Reference points: the facts-in-the-prompt baseline (base model + policy text, no tuning) scores fact **0.39**, format **0.00**; trainer `eval_loss` (eval_on_start) 4.379 → 0.625 for LoRA. The "before" for #1/#2 is the untouched base **without** facts (what you get by doing nothing); for #3 it is the SFT model. Honest reading: LoRA buys the **format** (0.00 → 0.83) and most of the baseline's fact coverage *without* any facts in the prompt; the NF4-simulated base on a 135M model is clearly worse; and our short, high-LR DPO sharpened the ranking but cost generation quality — a tuning problem, not a reason to skip evals. Numbers come from one deterministic run.

What we shrank: a 135M model, 120 SFT rows, 48 DPO pairs, 3 + 2 epochs; QLoRA is simulated on CPU (the real 4-bit path runs automatically when CUDA + `bitsandbytes` are present). The optional Snowflake "teacher" paraphrase check ran in labelled MOCK mode (the PAT in the shared `.env` was rejected).

---

## 12. Interview corner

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

**Q: What are the three tricks that make QLoRA work, and what does it cost?**
A: (1) **NF4** — 16 levels at normal-distribution quantiles, better than uniform int4 for bell-shaped weights; (2) **double quantisation** — quantise the per-block (64) absmax scales to 8 bit, ~0.37 bit/param saved (4.5 → ~4.13 bits); (3) **paged optimizers** — optimizer state pages to CPU RAM on spikes. Weights de-quantise to bf16 per matmul; only the adapter trains. Cost: ~20–30% slower steps, no exact merge into 4-bit weights, and small models (our 135M simulation: combined 0.58 → 0.37) tolerate 4-bit noise worse than 7B+.

**Q: Does QLoRA match LoRA quality?**
A: At 7B–65B the paper shows parity with 16-bit fine-tuning because the adapter absorbs the quantisation noise. Verify on your model: compare the pre-training eval loss of the quantised vs fp base and the post-training held-out score. On our 135M toy it did *not* match — don't extrapolate in either direction.

**Q: Explain DPO's loss and what β does.**
A: `−log σ(β[(logπ(c)−logπ_ref(c)) − (logπ(r)−logπ_ref(r))])`: raise chosen relative to a frozen reference, lower rejected. `β` is the strength of the implicit KL leash — high β stays near the SFT model, low β moves boldly and risks fluency loss. 0.1 is the usual start; the reference must be the SFT model.

**Q: DPO vs RLHF/PPO — and DPO vs SFT?**
A: RLHF trains a reward model then runs an unstable RL loop; DPO folds the reward into the policy/reference ratio and is a plain supervised-style loss — cheaper and simpler, usually enough for style/safety/format preferences; PPO still wins with an online verifiable reward. SFT imitates demonstrations (what to say); DPO uses contrast (which is better) and is applied *after* SFT.

**Q: Your DPO run improved the margin but the generated answers got worse. What do you do?**
A: That is over-optimisation (it happened in our notebook: reward margin 0 → 3.2, combined score 0.58 → 0.49). Lower the learning rate or epochs, raise β, add more and more diverse pairs (ideally the model's own bad samples), add an SFT-loss regulariser, and gate release on held-out *generation* metrics, not preference accuracy.

**Q: Pick LoRA, QLoRA or DPO for: (a) tone change on a 1B model, (b) 13B on a 12 GB GPU, (c) the model sometimes quotes the wrong refund window.**
A: (a) LoRA; (b) QLoRA (13B in NF4 ≈ 7 GB of weights); (c) DPO on right-window vs wrong-window pairs *after* an SFT that fixes the format — or RAG if the window changes over time. They compose: LoRA/QLoRA = how you train (memory), SFT/DPO = what you train on (demonstrations vs preferences).
---

## 13. Sources

Course: **Nir Diamant, "Agents Towards Production"** (`github.com/NirDiamant/agents-towards-production`)

- `tutorials/fine-tuning-agents/fine_tuning_agents_guide.ipynb` — the primary source: SFT with **LoRA** on a small open model (`HuggingFaceTB/SmolLM2-135M-Instruct`) using Hugging Face **TRL (`SFTConfig`/`SFTTrainer`) + PEFT (`LoraConfig`)**, running **locally with no API key** (laptop CPU in minutes; CUDA/MPS when available). Contains the chat-JSONL data format, 80/20 split, quality-over-quantity data rules, `eval_on_start` baseline, held-out **new-phrasing test set** with KB fact lists, and the loss-curve analysis used in this note.
- `tutorials/runpod-gpu-deploy` — containerization + **RunPod serverless GPU deployment** for when you outgrow the laptop (same notebook dependencies: agent + model as an endpoint).
- `RAG_Techniques` (course repo) — **RAG vs fine-tuning**: RAG injects facts and avoids costly, static fine-tuning that goes stale (used for Section 1).

Supporting (not course material; the course tutorial covers the LoRA SFT path, so #2/#3 rest on these): the **QLoRA paper** (Dettmers et al., 2023 — NF4, double quantisation, paged optimizers), the **LoRA paper** (Hu et al., 2021), the **DPO paper** (Rafailov et al., 2023), and the Hugging Face **TRL** (`SFTTrainer`, `DPOTrainer`/`DPOConfig`) and **PEFT**/`BitsAndBytesConfig` docs.

Companion notebook (runs all three, measured table, ONE shared `.env`): [02-best-fine-tuning-techniques.ipynb](02-best-fine-tuning-techniques.ipynb).

---

## Study checklist (9 items — all three techniques)

- [ ] I can explain why fine-tuning **never injects facts** and why documents belong in a **RAG index**, then behavior/format goes to fine-tuning (course's RAG lesson).
- [ ] I can derive `W' = W + BA` and explain what rank `r`, alpha, and "3.5% trainable for 139M params" mean, and why QLoRA's 4-bit NF4 makes a 7B fit a laptop GPU.
- [ ] I can state the data rules: chat-JSONL, loss on assistant reply only, 500–1000+ deduped diverse examples, eval set written **first**, template = the base model's chat template.
- [ ] I can run and explain the TRL `SFTTrainer` + PEFT recipe (from Section 4) and name `gradient_checkpointing`, `paged_adamw_8bit`, and Unsloth as memory/speed levers.
- [ ] I can describe the evaluation protocol: `eval_on_start` baseline vs **facts-in-the-prompt baseline**, new-phrasing held-out set vs random validation split, fact-coverage + format metrics, and the DPO upgrade path — then "how do you know it worked?" with the loss-curve story.
- [ ] I can explain QLoRA's three tricks (NF4, double quantisation, paged optimizers), compute weight memory at fp16/int8/NF4 for a 7B and a 70B, and say why a 4-bit base cannot be merged exactly.
- [ ] I can write the `BitsAndBytesConfig` + `SFTConfig(optim="paged_adamw_8bit")` recipe from memory and say what the notebook simulated vs ran for real.
- [ ] I can write DPO's loss, name the reference model (the merged SFT model), explain β, and build `prompt/chosen/rejected` rows.
- [ ] I can read the 3-way table: when LoRA, when QLoRA, when DPO, why DPO's margin can rise while generation quality falls, and why facts still belong in RAG.