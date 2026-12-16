# 01 · Best RAG Techniques — Interview Study Guide

> Derived from the Nir Diamant GenAI course — `github.com/NirDiamant/RAG_Techniques` (notebooks under `all_rag_techniques/`), `evaluation/` notebooks, and `github.com/NirDiamant/Controllable-RAG-Agent`.
>
> **Headline thesis:** the single best *advanced* RAG technique in the course is **Corrective RAG (CRAG)** — it grades its own retrieval and corrects it instead of trusting it. The best *production* stack is **hybrid/fusion retrieval → reranking → contextual chunk headers → a correctness gate (CRAG/Self-RAG)**. Semantic-only vector RAG fails on multi-hop, ambiguous, or out-of-date questions; a correctness-gated pipeline recovers from bad retrieval instead of hallucinating.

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

## 2. Why CRAG is the best single technique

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

```
score(d) = Σ over searches 1 / (k + rank(d, search))   with k ≈ 60
```

RRF is a rank-based merge — no score normalization needed between heterogeneous retrievers, and it's robust to different score scales. This is *the* production default for retrieval quality.

### HyDE (Hypothetical Document Embeddings)

`HyDe_Hypothetical_Document_Embedding.ipynb`: for a query, first ask the LLM to **write a hypothetical answer/passage**, embed *that*, and retrieve with it. Bridges the query–document vocabulary gap ("give me the Q2 revenue" vs. docs that say "second-quarter earnings"). Tuning: it's only as good as the hypothetical document; on non-QA tasks (e.g. story search) it can hurt — evaluate before shipping. (The related `HyPE_Hypothetical_Prompt_Embeddings.ipynb` flips it: embed the query but augment prompts.)

### Reranking

`reranking.ipynb`: retrieve a wide net (top 50–100) with cheap bi-encoder similarity, then re-rank the shortlist with a **cross-encoder** that scores `(query, doc)` jointly (or an LLM judge). Precision ~free because you only pay the expensive model on a small set. Tuning: widen the first-stage `k` and pick a cross-encoder tuned for your domain. This is the single cheapest precision upgrade in production.

### Hierarchical indices (small-to-big)

`hierarchical_indices.ipynb`: index documents at multiple granularities (summary level + section + sentence). Retrieve from the *small, precise* level, then pass the *bigger parent* (full section/document) to the generator. Combines retrieval precision with generation context. This is the "small-to-big retrieval" interview talking point.

## 4. Corrective RAG (CRAG) in depth

Course source: `all_rag_techniques/crag.ipynb` (also available as a runnable script, `all_rag_techniques_runnable_scripts/crag.py`).

**Flow:**

```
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

## 9. Sources

All notebooks from `github.com/NirDiamant/RAG_Techniques`:

- Foundations: `all_rag_techniques/simple_rag.ipynb`, `all_rag_techniques/reliable_rag.ipynb`
- Chunking: `all_rag_techniques/choose_chunk_size.ipynb`, `all_rag_techniques/semantic_chunking.ipynb`, `all_rag_techniques/proposition_chunking.ipynb`, `all_rag_techniques/contextual_chunk_headers.ipynb`, `all_rag_techniques/context_enrichment_window_around_chunk.ipynb`
- Retrieval: `all_rag_techniques/fusion_retrieval.ipynb`, `all_rag_techniques/reranking.ipynb`, `all_rag_techniques/hierarchical_indices.ipynb`, `all_rag_techniques/HyDe_Hypothetical_Document_Embedding.ipynb`, `all_rag_techniques/HyPE_Hypothetical_Prompt_Embeddings.ipynb`, `all_rag_techniques/query_transformations.ipynb`, `all_rag_techniques/contextual_compression.ipynb`, `all_rag_techniques/adaptive_retrieval.ipynb`
- Correctness gates: `all_rag_techniques/crag.ipynb`, `all_rag_techniques/self_rag.ipynb`
- Advanced architectures: `all_rag_techniques/raptor.ipynb`, `all_rag_techniques/Microsoft_GraphRag.ipynb`, `all_rag_techniques/light_rag.ipynb`, `all_rag_techniques/graph_rag.ipynb`, `all_rag_techniques/Agentic_RAG.ipynb`, `all_rag_techniques/memorag.ipynb`
- Evaluation: `evaluation/evaluation_deep_eval.ipynb`, `evaluation/evaluation_grouse.ipynb`, `evaluation/end-2-end_rag_evaluation.ipynb`, `evaluation/define_evaluation_metrics.ipynb`
- Related repo: `github.com/NirDiamant/Controllable-RAG-Agent`

---

## ✅ Study checklist

1. **Recite the decision rule:** prompt vs. RAG vs. fine-tune — and defend *"fine-tune for behavior, RAG for facts."*
2. **Draw the CRAG flow from memory:** retrieve → evaluate (Correct/Incorrect/Ambiguous) → route (web search fallback) → knowledge refinement → generate; explain what each stage exists for.
3. **Compare CRAG vs. Self-RAG** on control point, fallback, and cost — and say when you'd pick one over the other.
4. **Stack the production default and justify every piece:** hybrid/RRF → cross-encoder reranking → contextual chunk headers → correctness gate; know *which* failure each component kills.
5. **Define the four RAGAS metrics** (faithfulness, answer relevancy, context precision/recall) and name the course's evaluation notebooks (`evaluation_deep_eval` / `evaluation_grouse` / `end-2-end_rag_evaluation`) plus when to run an end-to-end eval.
