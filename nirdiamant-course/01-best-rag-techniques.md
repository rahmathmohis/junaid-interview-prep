# 01 · Best RAG Techniques — Interview Study Guide

> Derived from the Nir Diamant GenAI course — `github.com/NirDiamant/RAG_Techniques` (notebooks under `all_rag_techniques/`), `evaluation/` notebooks, and `github.com/NirDiamant/Controllable-RAG-Agent`.
>
> **Top 3, ranked:** **#1 Corrective RAG (CRAG)** · **#2 Hybrid fusion (BM25 + dense, RRF) + cross-encoder reranking (+ contextual chunk headers)** · **#3 Self-RAG** — see [Top 3 at a glance](#top-3-at-a-glance) below.
>
> **Headline thesis (#1):** the single best *advanced* RAG technique in the course is **Corrective RAG (CRAG)** — it grades its own retrieval and corrects it instead of trusting it. The best *production* stack is **hybrid/fusion retrieval → reranking → contextual chunk headers → a correctness gate (CRAG/Self-RAG)**. Semantic-only vector RAG fails on multi-hop, ambiguous, or out-of-date questions; a correctness-gated pipeline recovers from bad retrieval instead of hallucinating.

---

## Top 3 at a glance

The course's RAG material boils down to three techniques, ranked by how much *trust* they add to a production assistant. They are **not** mutually exclusive — #2 is the backbone that #1 and #3 sit on.

| Rank | Technique | One-line why | When to pick it | Cost / latency | Course source |
|---|---|---|---|---|---|
| **#1** | **Corrective RAG (CRAG)** | Only technique that *recovers* from bad retrieval: grade → route → (web) → refine | Stale/incomplete KB, drifting questions, web is an acceptable source | ~2 LLM calls (grader + generator) + a web call on bad retrieval; +200–1500 ms | `all_rag_techniques/crag.ipynb` |
| **#2** | **Hybrid fusion (BM25 + dense, RRF) + cross-encoder rerank (+ contextual chunk headers)** | Fixes the *recall and ranking* errors that cause most bad answers; cheapest big win | Always — it is the retrieval backbone; the only thing you do when budget is tiny | 1 generation call; reranker = O(shortlist) forward passes (tens of ms on CPU); headers = one-off index-time cost | `all_rag_techniques/fusion_retrieval.ipynb`, `all_rag_techniques/reranking.ipynb`, `all_rag_techniques/contextual_chunk_headers.ipynb` |
| **#3** | **Self-RAG** | Decides *whether* to retrieve and checks the *answer* against the evidence; abstains instead of guessing | Mixed traffic (small talk, off-topic), closed-world/regulated domains where a confident wrong answer is costly | ~4-5 LLM calls per question (gate, IsRel, draft, IsSup, IsUse) + 2 per regeneration | `all_rag_techniques/self_rag.ipynb` |

### Run it yourself

> **Notebook:** [`01-best-rag-techniques.ipynb`](01-best-rag-techniques.ipynb) (same folder) runs **all three techniques** on one "BrightDesk SaaS support assistant" scenario and ends with a measured 3-way table.
> **Setup:** put your **Snowflake PAT** in the **ONE shared `.env`** (see [`.env.example`](.env.example)): `LLM_API_KEY` = a valid PAT (Snowsight → Profile → Programmatic access tokens), `LLM_MODEL` = the Cortex model; optional `TAVILY_API_KEY` for live web fallback. Notebooks read it through `course_env.py`. No/invalid key → every LLM step falls back to a *labelled* mock and the notebook still runs top to bottom.

**Measured on the notebook's mock path** (no live LLM; 9-chunk BrightDesk KB, MiniLM embeddings + ms-marco cross-encoder):

| Retrieval ablation (12 questions) | Recall@1 | Recall@2 | MRR@5 |
|---|---|---|---|
| dense only | 0.67 | 0.83 | 0.806 |
| BM25 only | 0.67 | 0.83 | 0.771 |
| hybrid (RRF) | 0.83 | 0.92 | 0.892 |
| hybrid + rerank | 0.83 | **1.00** | **0.917** |
| hybrid + contextual headers + rerank | 0.83 | 0.92 | 0.903 |

| 3-way (12 questions: 6 KB, 2 web-only, 2 chit-chat, 2 unsupported-claim traps) | Correct | LLM calls/q | Routes used |
|---|---|---|---|
| #1 CRAG | 8/12 (KB 6/6, web 2/2, chat 0/2, trap 0/2) | 2.0 | retrieved 6 · retrieved+web 4 · web_fallback 2 |
| #2 Hybrid + rerank (no gate) | 6/12 (KB 6/6, web 0/2, chat 0/2, trap 0/2) | 1.0 | retrieved (ungated) 12 |
| #3 Self-RAG | **10/12** (KB 6/6, web 0/2, chat 2/2, trap 2/2) | 3.9 | self_rag 6 · abstain 4 · no_retrieve 2 |

Read it as: every technique wins the column that stresses *its* failure mode — CRAG owns the web-only facts, Self-RAG owns chit-chat and traps, hybrid+rerank is the cheapest and ties on plain KB questions. Faithfulness is 1.00 for all three on the mock path because the mock generator is extractive (faithful by construction); the live-LLM run is where faithfulness separates. Mock *drafting* in Self-RAG is simulated (an over-confident first draft); the critics, regenerate and abstain logic are real code. Small corpus (9 chunks) ⇒ differences are directional, not statistically significant.

---

## 1. Overview — why RAG beats fine-tuning for facts

RAG and fine-tuning solve different problems. Fine-tuning bakes knowledge *into weights*: it is static, expensive to update, expensive to run well, and it trades away the LLM's generality. RAG treats the LLM as a reasoning engine and keeps knowledge *outside* in an index: update the index, and the system instantly knows new facts.

| | RAG | Fine-tuning |
|---|---|---|
| Knowledge freshness | Live (re-index = update) | Frozen at train time |
| Traceability / citations | Retrieval is inspectable | Opaque weights |
| Cost of an update | Re-chunk + re-embed | New training run |
| Hallucination risk on private facts | Lower (grounded in retrieved text) | Higher (recalls garbled memories) |
| When it's the right tool | Facts, citations, constantly changing docs | Style, format, domain *behavior*, reasoning skill |

**One-line decision rule:**

- **Prompt** → the knowledge is already in the model, or you can explain it in a sentence.
- **RAG** → the answer depends on specific, current, or private facts (docs, DBs, APIs). *Default choice.*
- **Fine-tune** → you need the model to *behave* differently (tone, format, tool-calling discipline, a domain whose "knowledge" is really a learned skill), and you have a training set.

The course's `simple_rag.ipynb` is the minimal recipe (chunk → embed → store → retrieve → inject → generate) and `reliable_rag.ipynb` is the production-hardened version that adds sentence-window retrieval, reranking, and an evaluation harness. Rule of thumb to quote in interviews: *"fine-tune for **behavior**, RAG for **facts**."*

## 2. #1 — Why CRAG is the best single technique

**The failure mode of vanilla RAG.** A plain retrieve-then-generate pipeline assumes the top-k chunks are correct. In reality retrieval has a false-positive rate: top-k often returns *plausible-looking but irrelevant* chunks (out-of-date articles, wrong entities, partial matches). The generator then confidently elaborates on the wrong context — a hallucination that *looks* grounded.

**CRAG (Corrective RAG)** — `all_rag_techniques/crag.ipynb` — fixes this by inserting a **retrieval evaluator** between retrieval and generation:

1. **Evaluate:** a lightweight evaluator (T5-based, per the original paper; an LLM works too) scores each retrieved document as `Correct`, `Incorrect`, or `Ambiguous`.
2. **Route:**
   - `Correct` → keep the retrieved context.
   - `Incorrect` / `Ambiguous` → **don't generate from bad context**; fall back to **web search** to fetch fresh, on-topic evidence.
3. **Refine (knowledge refinement):** decompose the (vector + web) evidence into "knowledge strips", filter out strips with low relevance to the query, keep the useful ones.
4. **Generate:** the LLM answers using only the refined, filtered knowledge.

Why it is the best *single* technique in the course: it is the only one that **closes the loop on its own retrieval quality**. Every other ingredient (chunking, reranking, fusion) improves the *expected* quality of what is retrieved; CRAG is the safety net when those still miss, which is exactly when production RAG fails visibly.

**When CRAG wins:** ambiguous queries, multi-hop questions where intermediate evidence is missing, stale-index questions (the web fallback rescues you), and high-stakes domains where a confident wrong answer is worse than an answer that says "here's what I found and where."

**When CRAG fails / costs:** extra latency (evaluator + possible web search + refinement), reliance on web-search availability/quality, extra token cost, and it cannot fix a *fundamentally unanswerable* question. Also, the evaluator itself is a model — it can misgrade. Mitigate with a calibrated threshold and treat `Ambiguous` as segregated-but-not-discarded evidence.

## 3. Foundation building blocks

Think of these as the "retrieval engineering" layer. Each notebook in the course comes with a *why* and a *tuning knob*.

### Chunking (garbage in → garbage out)

| Technique | Notebook | Idea | Tuning guidance |
|---|---|---|---|
| Fixed-size + overlap | `choose_chunk_size.ipynb` | Split by chars/tokens with overlap | Sweep chunk size vs. retrieval quality; no universal size — depends on doc density and embedding model |
| Semantic chunking | `semantic_chunking.ipynb` | Break where embedding similarity drops (topic shifts) | Threshold on cosine-distance gaps; tune the breakpoint percentile |
| Proposition chunking | `proposition_chunking.ipynb` | LLM decomposes text into self-contained atomic "propositions" (one fact each) | Great recall & precision; slow + costly — use offline, for curated corpora |
| Contextual chunk headers | `contextual_chunk_headers.ipynb` | LLM writes a short *header* per chunk so each chunk embeds with its document context | Big win in production; let the header carry entity/context the chunk body lacks |

The `choose_chunk_size.ipynb` notebook is the course's most-cited lesson: **measure, don't guess**. The same corpus + embedding model, chunked at 256 vs. 512 vs. 1024 tokens, produces very different retrieval hits, so tune against your evaluation set.

### Embeddings

Pick a model matched to your language/domain; embed **documents** at index time and the **query** at query time in the same space. Sentence-transformer / OpenAI-compatible models are the course defaults. Tuning notes: normalize embeddings for cosine similarity, choose dimensionality vs. latency, and re-embed when you change models (mixing old/new embeddings silently poisons results).

### Hybrid / Fusion retrieval (RRF)

`fusion_retrieval.ipynb` combines **dense** (semantic) and **sparse** (BM25/keyword) retrieval. Dense catches paraphrase, sparse catches exact identifiers, names, codes, and niche terms. Merge is done with **Reciprocal Rank Fusion (RRF)**:

```text
score(d) = Σ over searches 1 / (k + rank(d, search))   with k ≈ 60
```

RRF is a rank-based merge — no score normalization needed between heterogeneous retrievers, and it's robust to different score scales. This is *the* production default for retrieval quality.

### HyDE (Hypothetical Document Embeddings)

`HyDe_Hypothetical_Document_Embedding.ipynb`: for a query, first ask the LLM to **write a hypothetical answer/passage**, embed *that*, and retrieve with it. Bridges the query–document vocabulary gap ("give me the Q2 revenue" vs. docs that say "second-quarter earnings"). Tuning: it's only as good as the hypothetical document; on non-QA tasks (e.g. story search) it can hurt — evaluate before shipping. (The related `HyPE_Hypothetical_Prompt_Embeddings.ipynb` flips it: embed the query but augment prompts.)

### Reranking

`reranking.ipynb`: retrieve a wide net (top 50–100) with cheap bi-encoder similarity, then re-rank the shortlist with a **cross-encoder** that scores `(query, doc)` jointly (or an LLM judge). Precision ~free because you only pay the expensive model on a small set. Tuning: widen the first-stage `k` and pick a cross-encoder tuned for your domain. This is the single cheapest precision upgrade in production.

### Hierarchical indices (small-to-big)

`hierarchical_indices.ipynb`: index documents at multiple granularities (summary level + section + sentence). Retrieve from the *small, precise* level, then pass the *bigger parent* (full section/document) to the generator. Combines retrieval precision with generation context. This is the "small-to-big retrieval" interview talking point.

## 4. #1 in depth — Corrective RAG (CRAG)

Course source: `all_rag_techniques/crag.ipynb` (also available as a runnable script, `all_rag_techniques_runnable_scripts/crag.py`).

**Flow:**

```text
Query
  │
  ▼
Retrieval (vector index [+ web search candidates])
  │
  ▼
┌──────────────────────────────┐
│  RETRIEVAL EVALUATOR         │  scores each doc: Correct | Incorrect | Ambiguous
└──────────────────────────────┘
  │
  ├─ Correct ────────────────► keep docs (strip out weak ones)
  ├─ Incorrect ─────────────► WEB SEARCH fallback (fresh, on-topic docs)
  └─ Ambiguous ─────────────► web search to *augment*, not replace
                                    │
                                    ▼
                        KNOWLEDGE REFINEMENT
                        · decompose evidence into atomic "strips"
                        · drop strips unrelated to the query (lightweight filter)
                        · keep/re-rank the useful ones
                                    │
                                    ▼
                              GENERATION
                        prompt: query + refined knowledge only
```

**Runnable sketch (LangChain-style):**

```python
from typing import Literal
from langchain.llms import BaseLLM
from langchain.embeddings import OpenAIEmbeddings
from langchain.vectorstores import FAISS
from langchain.tools import DuckDuckGoSearchRun

def evaluate_documents(query: str, docs: list[str], grader_llm) -> list[str]:
    """Grade each retrieved doc: Correct / Incorrect / Ambiguous."""
    verdict = []
    for d in docs:
        score = grader_llm(
            f"Document:\n{d}\n\nQuery: {query}\n"
            "Rate whether the document answers the query: "
            "Correct, Ambiguous (partial/uncertain), or Incorrect."
        ).strip().lower()
        verdict.append(score)
    return verdict

def refine_knowledge(query: str, evidence: list[str], llm) -> str:
    """Split evidence into knowledge strips, drop irrelevant ones, join."""
    strips = []
    for doc in evidence:
        parts = llm(f"Split this text into atomic facts:\n{doc}").split("\n")
        relevant = [p for p in parts if llm(
            f"Is this fact relevant to: '{query}'?\n{p}").strip() == "yes"]
        strips += relevant
    return "\n".join(strips[:8])   # cap context window

def crag_answer(query: str, llm, embedder, index, web_tool,
                max_docs: int = 5) -> str:
    # 1. Retrieve from vector index
    retrieved = [d.page_content for d in index.similarity_search(query, k=max_docs)]

    # 2. Evaluate retrieval
    verdicts = evaluate_documents(query, retrieved, llm)
    usable    = [d for d, v in zip(retrieved, verdicts) if v == "correct"]
    ambiguous = [d for d, v in zip(retrieved, verdicts) if v == "ambiguous"]

    # 3. Corrective route: web search when retrieval is weak
    if not usable:
        web_docs = web_tool.run(query)[:3]          # web-search fallback
        evidence = web_docs + ambiguous
    elif len(ambiguous) > 0:
        web_docs = web_tool.run(query)[:2]          # augment with web evidence
        evidence = usable + web_docs
    else:
        evidence = usable                           # retrieval was good

    # 4. Knowledge refinement: keep only query-relevant strips
    refined = refine_knowledge(query, evidence, llm)

    # 5. Generate from refined knowledge only
    return llm(f"Use ONLY this evidence: {refined}\n\nAnswer: {query}")

# Usage
# index = FAISS.from_documents(docs, OpenAIEmbeddings())
# answer = crag_answer(q, llm=ChatOpenAI(model="gpt-4o-mini"),
#                      embedder=emb, index=index,
#                      web_tool=DuckDuckGoSearchRun())
```

**Interview-able nuances:**

- The original CRAG paper uses a **lightweight T5-based evaluator** (score → 3 classes with a calibration threshold, then take top-k per class) — cheap enough to run per request; an LLM grader is the pragmatic course implementation.
- **Knowledge refinement** (strip generation + relevance filter) is what stops the web fallback from *adding* noise; both vector and web evidence pass through it.
- CRAG composes *with* every building block in §3: fusion retrieval + reranking before the evaluator means fewer `Incorrect` calls, cheaper and faster.

## 4b. #2 in depth — Hybrid fusion + cross-encoder reranking (+ contextual chunk headers)

Course sources: `all_rag_techniques/fusion_retrieval.ipynb`, `all_rag_techniques/reranking.ipynb`, `all_rag_techniques/contextual_chunk_headers.ipynb`.

**Intuition.** Retrieval errors are the root cause of most RAG failures — and they come in two flavours. *Recall errors*: the right chunk is not in the candidate set (dense embeddings blur exact tokens like `SCIM`, `ticket.created`, error codes; BM25 misses paraphrase). *Ranking errors*: the right chunk is in the set but at rank 7, below distractors. Hybrid fusion attacks recall, the cross-encoder attacks ranking, and contextual headers attack the third silent failure — a chunk that has *lost its subject* ("Annual plans are billed yearly…" — which product?).

**How it works, step by step.**

1. **Index twice:** embed every chunk (dense, normalized) *and* build a BM25 index over the same chunks.
2. **(Optional, index-time) contextual headers:** an LLM writes a ≤12-word header per chunk (document + topic); prepend it *before* embedding and BM25. One-off cost, no query-time cost.
3. **Wide net:** per query take the top ~15–50 from dense and from BM25 independently.
4. **RRF merge:** `score(d) = Σ 1/(k + rank_r(d))`, `k ≈ 60`; rank-only, so no score normalization is needed between a cosine and an unbounded BM25 score. A doc ranked 3rd by *both* beats a doc ranked 1st by one.
5. **Cross-encoder rerank:** score `(query, chunk)` *jointly* for the fused top ~10–50, keep the best 3–5. Precision for the price of a small model on a short list.

```python
import numpy as np
from rank_bm25 import BM25Okapi
from sentence_transformers import SentenceTransformer, CrossEncoder

embedder = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")
reranker = CrossEncoder("cross-encoder/ms-marco-MiniLM-L-6-v2")
RRF_K = 60  # standard RRF smoothing constant

def tokenize(t: str) -> list[str]:
    import re
    return re.findall(r"[a-z0-9]+", t.lower())

def build_index(chunks: list[str], headers: list[str] | None = None):
    """Index header-enriched chunks for BOTH dense and BM25 retrieval."""
    texts = [f"{h}. {c}" for h, c in zip(headers, chunks)] if headers else chunks
    emb = embedder.encode(texts, normalize_embeddings=True)
    return {"texts": texts, "emb": np.asarray(emb), "bm25": BM25Okapi([tokenize(t) for t in texts])}

def rrf(rank_lists: list[list[int]], top_k: int) -> list[int]:
    """Reciprocal Rank Fusion over several ranked lists of doc ids."""
    fused: dict[int, float] = {}
    for ranked in rank_lists:
        for pos, doc in enumerate(ranked):
            fused[doc] = fused.get(doc, 0.0) + 1.0 / (RRF_K + pos + 1)
    return sorted(fused, key=fused.get, reverse=True)[:top_k]

def hybrid_rerank(query: str, idx: dict, wide: int = 15, shortlist: int = 10, top_k: int = 3) -> list[str]:
    """BM25 ∪ dense -> RRF -> cross-encoder rerank."""
    q = embedder.encode([query], normalize_embeddings=True)[0]
    dense = np.argsort(idx["emb"] @ q)[::-1][:wide].tolist()
    sparse = np.argsort(idx["bm25"].get_scores(tokenize(query)))[::-1][:wide].tolist()
    cand = rrf([sparse, dense], top_k=shortlist)
    scores = reranker.predict([(query, idx["texts"][i]) for i in cand])
    best = [cand[j] for j in np.argsort(scores)[::-1][:top_k]]
    return [idx["texts"][i] for i in best]
```

**Pitfalls.**

- Reranking a list that **doesn't contain** the answer is useless — widen `wide`/`shortlist` first (recall before precision).
- Cross-encoder latency scales with shortlist size × chunk length; cap both. Domain-mismatched rerankers can *hurt* — validate on your own set.
- Mixing old and new embeddings after a model swap silently poisons the index; keep the embedder name in index metadata.
- LLM-written headers can hallucinate context — generate them from the *document*, spot-check, and keep them short.
- Tokenization matters for BM25 (`ticket.created` vs `ticket created`; strip possessives) and tiny corpora give noisy IDF.

**Evaluation.** Build a gold set `(question, gold document, gold phrase)`; define a chunk as relevant only if it comes from the gold doc *and* contains the phrase. Report **Recall@k** and **MRR**, and **ablate** one ingredient at a time (dense → BM25 → hybrid → +rerank → +headers). On the notebook's 9-chunk KB: MRR 0.806 (dense) / 0.771 (BM25) → 0.892 (hybrid) → **0.917** (+rerank); adding headers gave 0.903, i.e. *no gain on a corpus this small* — headers pay off on large corpora with many look-alike chunks, so measure before shipping. Then check end-to-end with context precision/recall (`evaluation/end-2-end_rag_evaluation.ipynb`).

## 5. Self-RAG — reflection tokens

Course source: `all_rag_techniques/self_rag.ipynb`.

Self-RAG trains/coaxes the model to emit **reflection tokens** that control retrieval and self-critique generation:

| Token family | What it decides |
|---|---|
| `Retrieve` / `NoRetrieve` | Should we retrieve at all for this query? |
| `IsRel` (relevance) | Is the retrieved context relevant to the query? |
| `IsSup` (support) | Is the answer supported by the context? |
| `IsUse` (utility) | Is the answer useful to the user? |

The model can skip retrieval entirely when it doesn't need facts, then criticizes its own draft against the evidence (support) — a *learned* generation-time gate.

**CRAG vs. Self-RAG** — the classic comparison:

| | CRAG | Self-RAG |
|---|---|---|
| Control point | Post-retrieval **evaluator + router** | Model **emits tokens** before/during generation |
| Fallback | **Web search** for bad retrieval | **Skip retrieval** + re-write/verify internally |
| Core mechanism | Pipeline component (external judge) | Model-internal reasoning/reflection |
| Cost | Added evaluator + search calls | Added tokens + trained/instructional behavior |
| Best at | Recovering from *bad context* | Reducing *unnecessary* retrieval + self-verification |

Both implement the same principle — **never trust retrieval blindly** — but CRAG is an architecture change you can bolt onto any stack, while Self-RAG is more of a model-behavior change. In production, teams usually start with CRAG-style gates because they don't require custom-trained reflectors.

## 5b. #3 in depth — Self-RAG: gate, critique, regenerate or abstain

Course source: `all_rag_techniques/self_rag.ipynb`.

**Intuition.** CRAG judges the *retrieved documents*. It never checks what the generator *did* with them, and it always retrieves — even for "thanks!". Self-RAG adds reflection at four points: *should I retrieve?* (`Retrieve`), *is this passage relevant?* (`IsRel`), *is my answer supported by it?* (`IsSup`), *is the answer useful?* (`IsUse`). Because it evaluates the **answer**, it is the one technique that can catch a fluent, well-retrieved answer that adds an unsupported claim ("yes, we have a lifetime plan for $499").

**How it works, step by step.**

1. **Retrieve gate** — an LLM judge (or regex + best-chunk-score threshold) decides if the message needs KB facts. No → answer conversationally, zero retrieval.
2. **Retrieve + `IsRel`** — hybrid + rerank (technique #2), then judge each passage; drop irrelevant ones. None left → **abstain**.
3. **Draft** from the kept passages.
4. **`IsSup`** — is every claim in the draft backed by the evidence (`fully / partially / no`)? Numbers and named entities are the usual culprits.
5. **Regenerate strictly once** ("quote only, say you can't confirm otherwise"); if still `no` → **abstain**.
6. **`IsUse`** — score utility 1–5 (log it; use it to pick among candidates in the paper's per-passage variant).

```python
ABSTAIN = "I can't confirm that from the knowledge base, so I'd rather not guess."

def self_rag(query: str, llm, retrieve, max_regen: int = 1) -> dict:
    """Self-RAG loop. `llm(prompt)->str`, `retrieve(query)->list[str]` (hybrid+rerank)."""
    def ask_json(prompt: str):
        import json
        out = llm(prompt)
        return json.loads(out[out.find("{"): out.rfind("}") + 1])

    # [Retrieve] gate
    if not ask_json(f'Needs product facts from a KB? JSON {{"retrieve": true|false}}.\n{query}')["retrieve"]:
        return {"route": "no_retrieve", "answer": llm(f"Reply briefly, no product claims: {query}")}

    # [IsRel] keep only relevant passages
    passages = [p for p in retrieve(query)
                if ask_json(f'Does the passage help answer the question? JSON {{"relevant": true|false}}.'
                            f"\nQ: {query}\nP: {p}")["relevant"]]
    if not passages:
        return {"route": "abstain", "answer": ABSTAIN}

    evidence = "\n".join(passages)
    for attempt in range(max_regen + 1):
        rule = "Quote facts exactly; add nothing; say you cannot confirm otherwise." if attempt else "Answer helpfully."
        draft = llm(f"{rule}\nEVIDENCE:\n{evidence}\nQ: {query}")
        # [IsSup] claim-level support check
        sup = ask_json('Is every claim in ANSWER supported by EVIDENCE? JSON {"support": "fully|partially|no"}.'
                       f"\nEVIDENCE:\n{evidence}\nANSWER: {draft}")["support"]
        if sup == "fully" or (attempt == max_regen and sup == "partially"):
            use = ask_json(f'Utility of ANSWER for Q, 1-5. JSON {{"utility": n}}.\nQ: {query}\nANSWER: {draft}')["utility"]
            return {"route": "self_rag" if attempt == 0 else "self_rag (regen)", "answer": draft, "utility": use}
    return {"route": "abstain", "answer": ABSTAIN}
```

**Pitfalls.**

- **Cost/latency:** 4–5 LLM calls per question (+2 per regeneration). Batch the per-passage judgments into one call, gate cheaply first, and use a small model for the critics.
- **Judge unreliability:** an LLM critic that shares the generator's blind spots will pass its own hallucinations — use a different/cheaper-but-strict model or a rule-based check for numbers/entities (as the notebook's heuristic does).
- **Over-abstention:** too-strict `IsRel`/`IsSup` thresholds refuse answerable questions (in the notebook a hard paraphrase like "money-back window" gets no relevant passage under the mock critic) — tune on an eval set and track the abstain rate.
- **No recovery path:** unlike CRAG, Self-RAG's answer to a KB gap is *"can't confirm"*, not a web search — fine for closed-world support bots, wrong for open-ended research.
- The paper *trains* the reflection tokens; the course (and this guide) implements the same control flow with **prompted** critics — you lose some accuracy and gain flexibility.

**Evaluation.** Build slices, not one number: (a) *chit-chat* — did it skip retrieval and avoid reciting the KB? (b) *answerable* — correctness vs gold; (c) *unanswerable / trap* — did it abstain rather than assert? (d) abstain rate on answerable questions (false-refusal rate); (e) faithfulness/groundedness (RAGAS) of non-abstained answers; (f) #LLM calls and latency per route. On the notebook: Self-RAG 10/12 (chat 2/2, trap 2/2) vs CRAG 8/12 and hybrid 6/12 — but 0/2 on web-only facts, where CRAG is 2/2.

## 6. Advanced architectures

### RAPTOR — `all_rag_techniques/raptor.ipynb`

Build a **tree of summaries**: cluster chunks (by embeddings, e.g. GMM), summarize each cluster, cluster the summaries, recurse. A query can match either a leaf (specific fact) or an upper-level summary (cross-cutting theme). Answers zoom between *detail* and *the big picture*. Great when your docs are long or highly thematic; costs a multi-pass indexing pipeline. (The associated `relevant_segment_extraction.ipynb` is a helper.)

### Microsoft GraphRAG — `all_rag_techniques/Microsoft_GraphRag.ipynb`

Two-phase:

1. **Indexing:** LLM extracts **entities + relations** into a knowledge graph; community detection (Leiden) groups related nodes; each community gets an **LLM-written hierarchical summary**.
2. **Querying:** **global search** (map-reduce across community summaries — "global sensemaking", the *What are the overall themes?* answers plain vector RAG cannot give) and **local search** (walk the graph from matched entities for **multi-hop** reasoning).

### LightRAG — `all_rag_techniques/light_rag.ipynb`

A lighter graph-RAG: extract entities/relations, but keep the graph lean and support **dual-level retrieval** — low-level entity lookups and high-level theme/keyword lookups — plus incremental updates. Faster index/query than full GraphRAG at the cost of some global-sensemaking depth. Pick GraphRAG when you need corpus-wide synthesis; pick LightRAG when you need graph multi-hop on a budget. (`graph_rag.ipynb` is the LlamaIndex-flavored variant; `graph_rag_local_attribution.ipynb` adds per-answer attribution.)

### Agentic RAG — `all_rag_techniques/Agentic_RAG.ipynb` + `Controllable-RAG-Agent`

Give an **agent** the choice of tools: vector retrieval, structured queries (functions/DB), web search, calculators — and let it *plan and iterate*: decompose a question, call tools in order, evaluate progress, retry with a different tool. The `Controllable-RAG-Agent` repo (Nir Diamant) makes tool choice and iteration explicit and observable. This is where "advanced RAG" turns into "an AI system that happens to use retrieval" — and where evaluation gets genuinely hard.

**When to pick which:** factual Q&A over a stable corpus → hybrid + rerank + CRAG gate; long thematic documents → RAPTOR; entity-rich, relation-heavy corpora with "what's the relationship between X and Y?" → graph RAG; anything tool-driven or multi-step → agentic RAG.

## 7. Evaluation — you can't improve what you don't measure

RAG evals split into **retrieval metrics** (did we fetch the right paragraphs?) and **generation metrics** (did the LLM answer faithfully?). The course covers both.

**RAGAS-style (LLM-judge, reference-free) metrics:**

| Metric | What it measures |
|---|---|
| **Faithfulness** | Does the answer stick to the retrieved context? (hallucination check) |
| **Answer relevancy** | Does the answer address the question? |
| **Context precision** | Are the *relevant* chunks ranked early? (retrieval ordering) |
| **Context recall** | What fraction of the "gold" ground truth was retrieved? (retrieval coverage) |

**Course notebook paths (all under `evaluation/`):**

- `evaluation/evaluation_deep_eval.ipynb` — DeepEval: RAG/LLM metric suite (answer relevancy, faithfulness, context metrics) with a clean Python API.
- `evaluation/evaluation_grouse.ipynb` — GroUSE: unit-test-style evaluation with constructed scenarios and verdicts (the repo's SVG logo even features a grouse 🐦).
- `evaluation/end-2-end_rag_evaluation.ipynb` — end-to-end: build the Q&A dataset, run the whole pipeline, score everything, and compare configurations (this is the notebook that will catch a bad chunk size or embedding swap).
- Related: `evaluation/define_evaluation_metrics.ipynb`, `evaluation/open-rag-eval-example.ipynb`.

**Pipeline-level advice from the course:** create a gold Q&A set over your corpus → evaluate retrieval (context precision/recall) **and** generation (faithfulness/relevancy) → A/B every change (chunk size, retriever, reranker) against the baseline → keep a smoke suite that runs on every index change. CRAG specifically is evaluated by measuring how often the evaluator's verdict matches human judgment, and whether the web-fallback answers score higher on faithfulness than the original wrong-context answers.

## 7b. Which of the three should I use?

| Situation | Pick | Why |
|---|---|---|
| Closed, authoritative KB; failures are misses/rank errors; tight latency & cost | **#2 Hybrid + rerank (+ headers)** | 1 generation call; fixes recall and precision; prerequisite for the others |
| KB stale/incomplete; questions drift outside it; web is acceptable | **#1 CRAG** | Recovers from bad retrieval with fresh evidence; refinement filters noise |
| Mixed traffic (small talk), costly wrong answers, regulated/closed-world | **#3 Self-RAG** | Skips pointless retrieval, catches unsupported claims, abstains instead of guessing |
| High stakes *and* open-world | **#2 → #3 → #1 stacked** | Backbone retrieves; Self-RAG critics verify the draft; CRAG's web fallback fills true KB gaps |
| Almost no budget | **#2 only** | Everything else costs extra LLM calls per question |

Rule of thumb: **always build #2 first; add the gate your failure analysis demands** (stale KB → CRAG; unsupported claims or small-talk traffic → Self-RAG) and re-run the same eval set after each addition.

## 8. Interview corner

**Q: "Why didn't you just fine-tune?"**
*Fine-tuning changes behavior, not facts. Facts age; weights don't. RAG gives live knowledge, citations, and a per-answer inspection trail, at a fraction of the update cost. I fine-tune only when I need a behavior — tone, format discipline, tool calling — and I'd still pair it with RAG for private facts.*

**Q: "How do you stop hallucination?"**
*Three layers: (1) retrieval — hybrid/fusion + reranking so the context is actually right; (2) a correctness gate — CRAG grades retrieval and routes to web search when it's wrong, so we never generate from bad context, plus knowledge refinement filters the remains; (3) generation discipline — instruction to answer only from provided evidence, and eval (RAGAS faithfulness) to catch the residue. No single fix; defense in depth.*

**Q: "What is small-to-big retrieval?"**
*Retrieve at a fine granularity (sentences/small chunks) where similarity is precise, then hand the generator the enclosing big unit (parent section/doc) for context — e.g. hierarchical indices. Precision from small, context from big.*

**Q: "Hybrid vs dense vs sparse retrieval?"**
*Dense captures semantic paraphrase; sparse (BM25) captures exact tokens, names, codes, rare terms that embeddings blur. Hybrid merges both with RRF (rank-based sum, robust to score scales). Default to hybrid; it costs little and dominates both on most real corpora, especially where facts hinge on exact identifiers.*

**Q: "GraphRAG vs vector RAG?"**
*Vector RAG retrieves passages by similarity — great for "find the paragraph," weak for "synthesize across the corpus" or multi-hop relationships. GraphRAG builds entities+relations and community summaries, so it answers global theme questions (map-reduce over summaries) and multi-hop "how are X and Y connected" questions. Cost: graph indexing and query are heavier. I'd use vector RAG as the default and add graphs when questions are relational or corpus-wide.*

**Q: "When would CRAG's web-search fallback hurt you?"**
*When the corpus is authoritative and the web is not (internal docs, regulated data), or when latency/cost budgets are tight. In those cases an `Incorrect` verdict should escalate to a "can't answer based on available sources" response instead of a web call — refusing beats hallucinating.*

**Q: "Why is RRF better than adding the BM25 and cosine scores?"**
*The scores live on different scales (BM25 is unbounded, cosine ∈ [-1, 1]); a weighted sum needs per-query normalization and a tuned weight. RRF uses only ranks — `Σ 1/(60 + rank)` — so it is scale-free, rewards consensus between retrievers, and has one nearly-untuned constant.*

**Q: "What does a cross-encoder buy over a bi-encoder, and what does it cost?"**
*It reads `(query, chunk)` jointly, so it resolves qualifiers and negation a vector comparison blurs — in our ablation it moved MRR 0.892 → 0.917 and Recall@2 0.92 → 1.00. It costs one forward pass per candidate, so run it only on the fused shortlist (10–50) and cap chunk length.*

**Q: "Do contextual chunk headers always help?"**
*No — they restore lost subjects, which matters on large corpora with many look-alike chunks. On our 9-chunk KB they were neutral-to-slightly-worse (MRR 0.903 vs 0.917). Header generation is an index-time LLM cost, so ablate before adopting.*

**Q: "How does Self-RAG decide not to retrieve, and why does it matter?"**
*A `Retrieve` gate — an LLM judge or regex + a best-chunk-score threshold. It saves the retrieval/rerank/critic cost and, more importantly, stops "thanks!" from being answered with a KB dump (CRAG web-searched both chit-chat messages in our run).*

**Q: "What does Self-RAG catch that CRAG lets through?"**
*CRAG grades the retrieved documents, not the answer. Self-RAG's `IsSup` checks the generated answer claim-by-claim against the evidence, regenerates strictly once, and abstains if still unsupported — it was the only technique to pass both unsupported-claim traps (e.g., an invented "lifetime plan").*

**Q: "CRAG vs Self-RAG vs hybrid+rerank — which first, and why?"**
*Hybrid+rerank first: cheapest, always useful, and the other two consume its output. Then let failure analysis choose: stale/incomplete KB → CRAG; small-talk traffic or unsupported claims → Self-RAG. The measured trade-off: CRAG 2 LLM calls/q, Self-RAG ~4, hybrid 1.*

**Q: "What is Self-RAG's weak spot relative to CRAG?"**
*No recovery path: when the KB lacks the fact it abstains (0/2 on web-only questions in our run), whereas CRAG goes to the web (2/2). Pick by whether "I can't confirm" or "here's what the web says" is the acceptable failure mode.*

## 9. Sources

All notebooks from `github.com/NirDiamant/RAG_Techniques`:

- Foundations: `all_rag_techniques/simple_rag.ipynb`, `all_rag_techniques/reliable_rag.ipynb`
- Chunking: `all_rag_techniques/choose_chunk_size.ipynb`, `all_rag_techniques/semantic_chunking.ipynb`, `all_rag_techniques/proposition_chunking.ipynb`, `all_rag_techniques/contextual_chunk_headers.ipynb`, `all_rag_techniques/context_enrichment_window_around_chunk.ipynb`
- Retrieval: `all_rag_techniques/fusion_retrieval.ipynb`, `all_rag_techniques/reranking.ipynb`, `all_rag_techniques/hierarchical_indices.ipynb`, `all_rag_techniques/HyDe_Hypothetical_Document_Embedding.ipynb`, `all_rag_techniques/HyPE_Hypothetical_Prompt_Embeddings.ipynb`, `all_rag_techniques/query_transformations.ipynb`, `all_rag_techniques/contextual_compression.ipynb`, `all_rag_techniques/adaptive_retrieval.ipynb`
- Correctness gates: `all_rag_techniques/crag.ipynb`, `all_rag_techniques/self_rag.ipynb`
- Advanced architectures: `all_rag_techniques/raptor.ipynb`, `all_rag_techniques/Microsoft_GraphRag.ipynb`, `all_rag_techniques/light_rag.ipynb`, `all_rag_techniques/graph_rag.ipynb`, `all_rag_techniques/Agentic_RAG.ipynb`, `all_rag_techniques/memorag.ipynb`
- Evaluation: `evaluation/evaluation_deep_eval.ipynb`, `evaluation/evaluation_grouse.ipynb`, `evaluation/end-2-end_rag_evaluation.ipynb`, `evaluation/define_evaluation_metrics.ipynb`
- Related repo: `github.com/NirDiamant/Controllable-RAG-Agent`
- Top-3 techniques (all verified to exist in `github.com/NirDiamant/RAG_Techniques`): #1 `all_rag_techniques/crag.ipynb`; #2 `all_rag_techniques/fusion_retrieval.ipynb`, `all_rag_techniques/reranking.ipynb`, `all_rag_techniques/contextual_chunk_headers.ipynb` (LlamaIndex variants: `fusion_retrieval_with_llamaindex.ipynb`, `reranking_with_llamaindex.ipynb`); #3 `all_rag_techniques/self_rag.ipynb`
- Runnable companion for all three: [`01-best-rag-techniques.ipynb`](01-best-rag-techniques.ipynb) (shared `.env` via `course_env.py`)

---

## ✅ Study checklist

1. **Recite the decision rule:** prompt vs. RAG vs. fine-tune — and defend *"fine-tune for behavior, RAG for facts."*
2. **Draw the CRAG flow from memory:** retrieve → evaluate (Correct/Incorrect/Ambiguous) → route (web search fallback) → knowledge refinement → generate; explain what each stage exists for.
3. **Compare CRAG vs. Self-RAG** on control point, fallback, and cost — and say when you'd pick one over the other.
4. **Stack the production default and justify every piece:** hybrid/RRF → cross-encoder reranking → contextual chunk headers → correctness gate; know *which* failure each component kills.
5. **Define the four RAGAS metrics** (faithfulness, answer relevancy, context precision/recall) and name the course's evaluation notebooks (`evaluation_deep_eval` / `evaluation_grouse` / `end-2-end_rag_evaluation`) plus when to run an end-to-end eval.
6. **Explain the Top 3 and their ranking** (#1 CRAG, #2 hybrid+rerank(+headers), #3 Self-RAG) in one sentence each, and state why #2 is the backbone the other two sit on.
7. **Write RRF from memory** (`Σ 1/(60 + rank)`), say why it beats a score sum, and describe the ablation order dense → BM25 → hybrid → +rerank → +headers with Recall@k / MRR.
8. **Draw the Self-RAG loop** (Retrieve gate → IsRel → draft → IsSup → strict regenerate → abstain → IsUse) and name the two failures it fixes that CRAG does not (needless retrieval, unsupported claims).
9. **Fill the decision table from memory** — which of the three for: stale KB, closed-world regulated bot, tiny budget, high-stakes open-world — and quote the cost of each in LLM calls per question.
10. **Run the notebook** with the shared `.env` and explain why each technique wins the column it wins (CRAG: web-only facts; Self-RAG: chit-chat + traps; hybrid+rerank: cost).
