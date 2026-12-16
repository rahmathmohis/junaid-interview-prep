# 04 — Best Agent Memory Technique (Nir Diamant Course)

> Interview study guide. Headline claim: **the best memory approach is not a single technique — it is DUAL-MEMORY**: a short-term conversation buffer managed by **compaction** (sliding window / summary buffer / token budget) **plus** long-term stores with **retrieval**. The highest-leverage production implementation is **Mem0** (self-improving memory with hybrid vector + keyword + entity search that automatically extracts, updates and deletes memories). For relational / temporal reasoning, **knowledge-graph memory (Zep / Graphiti)** wins. Learn all three layers; they compose.

---

## 1. Overview — why agents forget

LLMs are functions of their input: each call starts with a blank slate. Without memory an agent:

- **Forgets context between turns** — the model API is stateless; the context window is the *only* state it has.
- **Hits the context window** — transcripts grow linearly with the conversation until tokens run out (and inference cost grows with `prompt_tokens`).
- **Loses long-horizon facts** — preferences, decisions, and identities learned in session 1 do not survive into session 2.
- **Stores everything, remembers nothing** — raw transcripts mean high recall of trivia and poor recall of what matters.
- **Drifts and contradicts itself** — stale or conflicting facts get re-injected with equal confidence.

Memory engineering is the discipline of making that state **durable, bounded, searchable, and self-correcting**.

### The 30-technique taxonomy (6 families)

The course ships 30 notebooks across 6 families — know this map cold; interviewers love it:

| # | Family | Notebooks | One-line idea |
|---|--------|-----------|---------------|
| 1 | **Short-term memory** | 01–05 | Keep the recent conversation in context (buffer / window / summary / token budget) |
| 2 | **Long-term memory** | 06–11 | Stores that persist across sessions (vector, entity, knowledge graph, episodic, semantic, procedural) |
| 3 | **Cognitive patterns** | 12–19 | How a human-like memory system works (working memory, consolidation, compaction, self-reflection, routing, forgetting) |
| 4 | **Retrieval & multi-agent** | 20–23 | Getting the right memory back (retrieval patterns, cross-session, shared memory, memory-as-tools) |
| 5 | **Frameworks** | 24–27 | Ready-made implementations (Graphiti, Mem0, Letta/MemGPT, Zep) |
| 6 | **Evaluation & production** | 28–30 | How to measure and ship it (evaluation, LoCoMo benchmarks, production patterns) |

**Anthropic's "7 layers of context engineering"** (effective context engineering for AI agents): (1) model weights, (2) tool-call latency & structure, (3) conversation structure, (4) context editing, (5) context compression, (6) context retrieval, (7) context construction. Everything this course calls "agent memory" maps to the top layers — editing, compressing, and retrieving what goes into the context — while weights (layer 1) stay fixed. That framing answers "where does memory live?": **inside the context you construct, not inside the model.**

### The dual-memory shape in one picture

```
                     ┌─────────────────────────────┐
   new turn ───────▶ │  SHORT-TERM (in context)    │
                     │  raw buffer ─▶ sliding win  │
                     │  ─▶ summary buffer ─▶ token │   compaction
                     └──────────────┬──────────────┘   (02,03,04,05,15)
                                    │ flushes / reflects
                                    ▼
                     ┌─────────────────────────────┐
                     │  LONG-TERM (retrieved)      │   Mem0 (25): extract,
                     │  vector + keyword + entity  │   update, delete, per-user
                     │  ── graph memory (Zep/      │   graph (24,27): relational
                     │     Graphiti) for relations │   + temporal queries
                     └─────────────────────────────┘
```

Every notebook in the course strengthens one node of this picture: 01–05 pick what stays in context, 06–11 what gets stored, 12–19 how the system manages itself, 20–23 how retrieval finds it, 24–27 how frameworks implement it, 28–30 how you prove it works.

---

## 2. Short-term layer — from buffer to compaction

The cheapest, most reliable memory is "keep the words in context." Five escalating techniques, each trading **fidelity for tokens**:

| Technique | What it keeps | Fidelity | Token cost | When to use |
|-----------|---------------|----------|------------|-------------|
| **Conversation buffer** (01) | Every raw message in context | Perfect (verbatim) | O(n), grows forever | Short chats, few turns, needs exact wording |
| **Sliding window** (02) | Last k messages/turns only | High for recent, zero for old | O(k), bounded | Long chats where only recent turns matter |
| **Summary memory** (03) | A rolling summary of everything so far | Condensed; details lost | ~constant (one summary block) | Very long conversations, budget-critical |
| **Summary buffer** (04) | Summary of *old* turns + raw buffer of *recent* turns | Best of both | Sum of both (bounded per step) | The default production choice — rare ground truth *and* recent verbatim |
| **Token buffer** (05) | Buffer truncated by an exact token budget (edge-triggered) | Precedes summary/graph compaction | Hard cap | When a hard token ceiling exists (e.g., 70% of a context window) |

### The compaction tradeoff table

Compaction is the umbrella term (15_memory_compaction): turn a growing transcript into something smaller *while keeping what matters*. Every compaction step is a tradeoff:

| Strategy | Tokens saved | Fidelity lost | Failure mode |
|----------|--------------|---------------|--------------|
| Sliding window | High | All pre-window turns | Agent "forgets" early instructions or constraints |
| Rolling summary | Very high | Verbatim quotes, numbers, mid-conversation corrections | Summary drift: details get hallucinated or erased over time |
| Summary buffer | Medium-high | Old raw turns only | Threshold tuning is fiddly (when to flush buffer → summary) |
| Token budget + eviction | Highest (hard cap) | Tail of the window + anything evicted | Important recent content evicted if priority is wrong |

Rule of thumb from the course 04/15: **summarize-in, never drop-in** when the fact may matter later — pre-window turns go to a summary *plus* (long-term) an external store, not to the void. In production you rarely pick one; you **stack** them: window → buffer → summary → long-term store, one "memory hierarchy."

### A token-aware summary buffer, in miniature

The mechanics of compaction are just bookkeeping plus one LLM call:

```python
class SummaryBuffer:
    def __init__(self, token_budget: int, summarize_every: int):
        self.raw: list[dict] = []        # recent turns, kept verbatim
        self.summary = ""                # rolling summary of flushed turns
        self.token_budget = token_budget
        self.summarize_every = summarize_every

    def add(self, turn: dict) -> str:
        self.raw.append(turn)
        if len(self.raw) < self.summarize_every:
            return self.context()        # budget not hit: no compaction yet
        # flush oldest turns into the summary (one LLM call, 04/15 style)
        self.summary = self._llm_summarize(self.summary, self.raw[: self.summarize_every])
        self.raw = self.raw[self.summarize_every:]
        if self._tokens(self.context()) > self.token_budget:
            self.raw = self.raw[-(self.summarize_every // 2):]   # token buffer eviction (05)
        return self.context()

    def context(self) -> str:            # what gets injected into the prompt
        return f"[summary]\n{self.summary}\n[recent]\n{self.raw}"

    def _tokens(self, text: str) -> int:      # tiktoken or provider tokenizer
        return int(len(text) / 4)             # rough heuristic for the sketch

    def _llm_summarize(self, prev: str, turns: list[dict]) -> str:
        return f"{prev} + distill({turns})"   # real impl: LLM call with a summary prompt
```

Read the class as the *policy* of the 02/04/05 notebooks: the window decides how much raw turn-history survives, the summary keeps older turns alive in compressed form, and the token budget is the hard backstop. The only judgment call is where the threshold sits — small summaries are cheap and lossy, large buffers are faithful and expensive.

---

## 3. Why Mem0 is the best framework

Mem0 (25_mem0_patterns; tutorials/agent-memory-with-mem0 on mem0 2.x) is the course's highest-leverage production memory: **self-improving memory**. It turns raw turns into a curated, per-user store with four behaviors:

1. **Automatic extraction** — after each turn, an LLM extracts durable facts ("Alice is a vegetarian", "project deadline is Friday").
2. **Hybrid retrieval** — a query is scored across **vector search + keyword (BM25-style) + entity graph**, combined into one ranked result set (2.x adds explicit hybrid search and reranker support).
3. **Update / delete on contradiction** — new information that conflicts with a stored memory **updates** it ("I actually do eat fish" replaces the old preference); clearly invalid memories can be **deleted**, so the store self-corrects instead of accumulating stale rows.
4. **Per-user scope** — every memory is namespaced by `user_id` (and `agent_id` / `app_id`), giving clean multi-tenant isolation — the same store serves many users/agents without cross-contamination.

Why it beats a raw vector store: a plain RAG store returns *both* "vegetarian" and "eats fish" with equal weight and never notices the contradiction. Mem0's extraction + update-on-contradiction keeps the store **consistent, not just searchable** — that is the "self-improving" part.

### Runnable sketch (mem0 2.x, ~30 lines)

```python
# pip install mem0[openai]
import os
from mem0 import Memory

os.environ["OPENAI_API_KEY"] = "sk-..."   # or configure a local/alternative LLM

m = Memory()                                # default config: vector + graph stores

USER = "alice"

# --- add: LLM extracts durable facts from the message, scoped per user
m.add("My name is Alice and I prefer French cuisine.", user_id=USER)
m.add("Actually, I'm now on a strict vegetarian diet.", user_id=USER)

# --- search: hybrid retrieval (vector + keyword + entity), per-user scope
hits = m.search("What does Alice like to eat?", user_id=USER)
for h in hits["results"][:3]:
    print(h["id"], h["memory"], round(h["score"], 3))

# --- the contradiction check: store should now hold ONE food preference
print("--- stored food memories ---")
for mem in m.get_all(user_id=USER)["memories"]:
    if "eat" in mem["memory"].lower() or "diet" in mem["memory"].lower():
        print(mem["id"], mem["memory"])

# --- update / delete by memory id
old = hits["results"][0]
m.update(old["id"], "Alice prefers Mediterranean cuisine.")   # revise a memory
m.delete(old["id"])                                            # remove a memory
```

What to notice: the app never writes "embeddings" directly — the client does extraction, dedup, conflict resolution, and scoping for you. (On the hosted platform you use `MemoryClient` with `client.add([...], user_id=...)` / `client.search(q, filters={"user_id": ...})`; the open-source `Memory` class is the course's local default.)

**Where Mem0 fits the recipe**: it *is* the long-term layer of dual-memory. Short-term still lives in your window/summary buffer; Mem0 provides the durable, retrieved half — and its extraction pipeline is exactly the "consolidation" pass a memory hierarchy needs.

### What the configuration actually looks like

`Memory()` with defaults spins up the full hybrid stack — you point each piece at an engine:

```python
from mem0 import Memory

config = {
    "llm": {"provider": "openai", "config": {"model": "gpt-4o-mini"}},
    "vector_store": {"provider": "qdrant", "config": {"collection_name": "my_agent"}},
    "graph_store": {"provider": "neo4j", "config": {"url": "bolt://localhost:7687"}},
    "embedder": {"provider": "openai", "config": {"model": "text-embedding-3-small"}},
}

m = Memory.from_config(config)     # hybrid store ready: vector + keyword (BM25) + entity graph
```

The entity graph is what powers the "who/what relates to this memory" part of hybrid search, and the vector+keyword arms cover semantic and exact-match queries respectively. Trade-offs to be honest about in an interview: Mem0 pays an LLM call per turn for extraction (fast for short turns, but not free), the graph component adds an operational dependency (Neo4j or similar), and its default is *background* memory — pair it with memory-as-tools (23) when the model must also save facts explicitly.

---

## 4. Knowledge-graph memory — when relationships matter

Vectors answer "what is similar to this?" Graphs answer "**how is this connected to that?**" and "**what changed over time?**" — queries a cosine-similarity store structurally cannot answer.

### Zep (27_zep_memory)

A purpose-built memory layer for agents built on **temporal knowledge graphs**:

- **Dialog classification** — every message is classified (fact, preference, plan, relationship, etc.) before extraction.
- **Entity extraction** — people, places, projects, and the predicates linking them land in a graph with time metadata.
- **Subgraph retrieval** — instead of top-k chunks, retrieval returns the *neighborhood* around relevant entities, so multi-hop relations come back in one shot.
- Temporal edges let you ask "who did Alice meet before the merger?" — *order* and *time* are first-class.

### Graphiti (24_graph_memory_graphiti)

Zep's open-source temporal graph engine, the evolution of the pattern:

- **Episodic → semantic graph** — raw episode data first forms episodic nodes; the framework then generalizes episodes into a **semantic layer** of entities and relationships (fast facts are distilled into a durable ontology).
- **Bi-temporal edges** — each edge records **valid time** (when the fact was true in the world) and **ingested time** (when the agent learned it) → the graph can answer "what did we believe back then?" *and* "what's true now?".
- **Time-aware search** — retrieval can filter "as of date X", which is what temporal reasoning benchmarks actually test.

### When graph beats vector (and vice-versa)

| Question type | Vector store | Knowledge graph |
|---|---|---|
| "What does Alice like to eat?" | ✔ top-k similarity nails it | ✔ also fine (entity lookup) |
| "Which of our clients share suppliers with Alice's company?" | ✘ no multi-hop notion | ✔ subgraph traversal, the point of the graph |
| "What changed in this account over the last quarter?" | ✘ chunks don't record valid-time | ✔ bi-temporal edges: diff the graph over time |
| "Find me anything similar to this bug report" | ✔ semantic similarity is exactly this | ✘ weaker at fuzzy similarity |

**The pragmatic hierarchy**: vectors for similarity recall, **graph overlays for relational and temporal questions**, and Mem0's entity graph is a lighter-weight middle ground that powers entity-based hits inside hybrid search.

---

## 5. Cognitive patterns — memory as a cognitive system

These notebooks model memory on human cognition; name-drop them precisely in interviews.

- **Working memory & context window (12)** — treat the context window as *working memory*: **pin** facts that must never leave (system constraints, user identity, goals) and **evict** what survived long enough to move to long-term storage.
- **Hierarchical layers (13)** — the architecture of section 2: sensory/raw buffer → working summary → consolidated long-term — each layer with different capacity, latency, and fidelity.
- **Memory consolidation (14)** — *actively maintain* the store: **merge** near-duplicate memories, **dedup** overlapping facts, reconcile contradictions, promote frequently-used items closer to the prompt. This is what Mem0's extraction loop automates.
- **Memory compaction (15)** — recursive summarization under token budgets; the "summarize-in, never drop-in" rule; the engine behind summary-buffer schools.
- **Self-reflection memory (16)** — at intervals (e.g., every k turns, or at turn boundaries), the agent **reflects on the conversation**: what did we decide, what does the user prefer, what should I remember? Reflection writes *durable* memories instead of hoping raw turns imply them.
- **Memory routing (17)** — a classifier decides *where* new information goes (short-term buffer → episodic → semantic → procedural) and *what* to retrieve per query — a small "traffic cop" in front of the memory system.
- **Forgetting & decay (19)** — decay scores: memories lose retrieval priority as access age grows and frequency drops; decay is *not* deletion — it ranks down so the store stays useful without growing without bound.

### Memory-as-tools (23) — Letta/MemGPT core memory

Expose memory operations **as tools the model itself calls** (26_letta_memgpt_patterns):

```python
TOOLS = [
    {  # "save this for later"
        "type": "function",
        "function": {
            "name": "save_memory",
            "description": "Persist a durable fact to long-term memory.",
            "parameters": {
                "type": "object",
                "properties": {
                    "fact": {"type": "string", "description": "The fact to remember"},
                    "category": {"type": "string", "enum": ["preference", "plan", "fact", "relationship"]},
                },
                "required": ["fact", "category"],
            },
        },
    },
    # + search_memory(query), forget_memory(memory_id), and a compact_buffer() tool
]
```

Letta/MemGPT manages a *core memory* (defined instructions/identity) plus *archival memory* (retrieval-backed), and the model decides — with `save_memory` / `search_memory` / `forget_memory` / compaction tools — when memory should grow or shrink. That is memory "in the model's hands," vs. Mem0's background extraction "out of the loop"; many systems do both (tools for explicit requests, background extraction for the rest).

---

## 6. Retrieval & evaluation — making memory correct, then proving it

### Retrieval patterns (20)

| Pattern | Idea | Use when |
|---|---|---|
| Semantic top-k | Embed query, fetch k nearest | Baseline; similar-content questions |
| **Recency boost** | Blend similarity with recency (decay/recency score) | User state questions ("what's your current plan?") |
| **Hybrid scoring** | Combine vector + keyword + entity scores (RAGFusion-style) | Precision + recall matter; proper nouns break pure vectors |
| Diversity (MMR) | Penalize redundant results so one topic doesn't crowd the list | Adversarial/broad questions |
| Reranking | Cross-encoder reranks candidate set after cheap first-pass | Highest-precision retrieval, at more latency |

### Cross-session & multi-agent memory

- **Cross-session memory (21)** — persist session state (decisions, unfinished tasks) and load it at session start; the bookends of every conversation are the highest-value injection points.
- **Multi-agent shared memory (22)** — a shared namespace agents read/write; needs **ownership and conflict rules** (who may update a fact?), versioning, and read-scoping — otherwise one agent's write poisons another's answer.

### The session loop that ties it together

Memory only pays off if it is wired into the agent's lifecycle — this is the pattern the 21 cross-session notebook builds:

```python
def run_session(user_id: str, user_input: str):
    # 1. load: pull durable context into the prompt before the first turn (21)
    profile = mem0.search("user identity and current objectives", user_id=user_id)
    short = summary_buffer.context()          # short-term state from the hierarchy
    context = {"profile": profile, "recent": short, "new_input": user_input}

    # 2. act: the model answers; input + reply are both logged for memory
    answer = agent.generate(context)

    # 3. store: background extraction persists durable facts (Mem0),
    #    while the short-term buffer compacts under its token budget
    mem0.add([{"role": "user", "content": user_input},
              {"role": "assistant", "content": answer}], user_id=user_id)
    summary_buffer.add({"role": "assistant", "content": answer})
    return answer
```

Load-before-answer, compact-during, save-after — the three hooks where all six families plug in. If you only remember one code-level idea from this course, remember this loop.

### Evaluation (28, 29)

Metrics on top of the *memory system*, not the agent:

- **Precision** — of the memories retrieved, how many are relevant? (Guard against context pollution.)
- **Recall** — of the facts that should be retrieved, how many came back? (The classic "the memory is there but retrieval missed it" failure.)
- **Staleness** — average age of facts used in answers; a "remember the deadline" system that returns a canceled deadline fails *quantity, not format*.
- **Contradiction rate** — how often the agent asserts facts that contradict the store or earlier assertions (what update-on-contradiction is designed to kill).

Benchmarks:

- **LoCoMo (29)** — Long Conversation Modeling: ~5k-turn conversations and 9 generative tasks; measures whether long-history *modeling* (compression + retrieval) preserves what matters over thousands of turns.
- **LongMemEval** — long-term memory benchmark with 5 core abilities: *information extraction, multi-session reasoning, temporal reasoning, knowledge update, abstention* (the model should *refuse* when memory is silent). Great anchor: "abstention" is a scored capability — hallucinating from an empty store is a memory failure.

### Production memory patterns (30)

- **TTL / expiry** — facts expire (Mem0 supports `expiration_date`); decay + expiry bound store growth.
- **Sharding** — partition by `user_id` / tenant to keep stores hot and queries fast.
- **Backups & replication** — the memory store becomes business data; treat it that way.
- **GDPR / right-to-erasure** — per-user deletion must actually delete (user-scoped namespaces make it a single call: `m.delete_all(user_id=USER)`-style operation, or per-id deletes).
- **Observability** — log extraction, update, and deletion events; alert when contradiction-update rate or retrieval precision degrades.

---

## 7. Interview corner

**"Buffer vs summary vs vector memory — which should you use?"**
Buffers are verbatim but unbounded; summaries are bounded but lossy; vector memory is durable and searchable but drops exact wording and needs retrieval machinery. Production answer: **dual/hierarchical** — a token-budgeted short-term layer (sliding window → summary buffer, with compaction) *plus* a vector-backed long-term store; summaries bridge the two so nothing evicted from the window is lost outright.

**"Mem0 vs Zep vs Letta/MemGPT?"**
Mem0 = background, self-improving memory: auto-extract, hybrid vector+keyword+entity search, update-on-contradiction, per-user scope — pick it when you want the store to maintain itself. Zep = temporal knowledge-graph memory with dialog classification and subgraph retrieval — pick it for relational/temporal questions. Letta/MemGPT = memory-as-tools the model calls, with core vs archival memory — pick it when the *agent* should explicitly drive what it remembers. They compose: e.g., Letta-style tool-calling on top of Mem0 extraction.

**"Episodic vs semantic vs procedural memory?"**
Episodic — specific past events with time/place ("last week Alice said X during the review"): time-boxed, retrieved when history matters. Semantic — distilled facts ("Alice prefers Mediterranean food"): current truth, used for grounding. Procedural — how-to knowledge ("on call, first check the runbook, then page the on-call") (11): skills/instructions that shape behavior rather than facts. The course's 09 / 10 / 11 notebooks; LongMemEval's *temporal reasoning* and *knowledge update* tests target exactly the episodic-vs-semantic boundary.

**"How do you stop memory going stale or contradicting itself?"**
Three moves: (1) **update-on-contradiction** — when new input conflicts with a stored memory, rewrite, don't append (Mem0's add pipeline does this); (2) **consolidation** — merge and dedup near-duplicates, promote/pin what's used, so the store stays consistent (14); (3) **decay + TTL + validation** — age facts out, expire them, and validate retrieval before injection (19, 30). Then *prove it* — measure contradiction rate and staleness (28), and test `knowledge update` + `abstention` on LongMemEval.

---

## 8. Sources

All from **github.com/NirDiamant/Agent_Memory_Techniques** — `all_techniques/<NN>_<name>/`:

- Short-term: `01_conversation_buffer_memory`, `02_sliding_window_memory`, `03_summary_memory`, `04_summary_buffer_memory`, `05_token_buffer_memory`
- Long-term: `06_vector_store_memory`, `07_entity_memory`, `08_knowledge_graph_memory`, `09_episodic_memory`, `10_semantic_memory`, `11_procedural_memory`
- Cognitive: `12_working_memory_context_window`, `13_hierarchical_memory_layers`, `14_memory_consolidation`, `15_memory_compaction`, `16_self_reflection_memory`, `17_memory_routing`, `19_forgetting_and_decay`
- Retrieval & multi-agent: `20_memory_retrieval_patterns`, `21_cross_session_memory`, `22_multi_agent_shared_memory`, `23_memory_with_tools`
- Frameworks: `24_graph_memory_graphiti`, `25_mem0_patterns`, `26_letta_memgpt_patterns`, `27_zep_memory`
- Evaluation & production: `28_memory_evaluation`, `29_memory_benchmarks_LoCoMo`, `30_production_memory_patterns`

Companion repos: github.com/NirDiamant/agents-towards-production — `tutorials/agent-memory-with-mem0` (hybrid vector+keyword+entity on mem0 2.x), `tutorials/agent-memory-with-redis` (dual-memory + semantic search); github.com/NirDiamant/GenAI_Agents — `all_agents_tutorials/memory-agent-tutorial.ipynb` (LangMem: semantic, episodic, procedural). Anthropic — *Effective context engineering for AI agents* (the 7 layers).

---

## Study checklist

1. Explain the 6-family / 30-notebook taxonomy and where each of these lives: compaction, consolidation, decay, routing.
2. Walk the short-term ladder (buffer → window → summary → summary buffer → token buffer) and justify the summary buffer default with the fidelity-vs-tokens tradeoff.
3. Argue the headline: why "best" = dual-memory, and why Mem0's auto-extract + hybrid retrieval + update-on-contradiction makes it the top production pick — be able to sketch its add/search/per-user flow from memory.
4. Contrast vector vs knowledge-graph memory with one concrete multi-hop and one temporal query; name what Zep and Graphiti each add.
5. Define the four evaluation metrics (precision, recall, staleness, contradiction) and the two benchmarks (LoCoMo, LongMemEval) — including why *abstention* is a scored capability.
