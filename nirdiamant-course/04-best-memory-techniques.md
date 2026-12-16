# 04 — Best Agent Memory Techniques: the TOP 3 (Nir Diamant Course)

> Interview study guide. Headline claim (technique **#1**): **the best memory approach is not a single technique — it is DUAL-MEMORY**: a short-term conversation buffer managed by **compaction** (sliding window / summary buffer / token budget) **plus** long-term stores with **retrieval**. The highest-leverage production implementation is **Mem0** (self-improving memory with hybrid vector + keyword + entity search that automatically extracts, updates and deletes memories). For relational / temporal reasoning, **knowledge-graph memory (Zep / Graphiti)** wins (technique **#2**). To keep either store small, fresh and precise you add **consolidation + reflection + forgetting** (technique **#3**). Learn all three; they compose.

---

## Top 3 at a glance

| Rank | Technique | One-line why | Pick it when | Cost / latency | Course source |
|---|---|---|---|---|---|
| **#1** | **Dual-memory** — token-budgeted short-term buffer + long-term semantic memory in Redis (Mem0-style hybrid scoring, update-on-contradiction, cross-session) | The default production answer: bounded context now, durable retrieval forever | Assistants that must remember preferences/goals across sessions; fuzzy "what do I know about X?" | 1 embedding + hybrid score per query (~10-20 ms with MiniLM in our run) + an LLM extraction call per turn in production | `Agent_Memory_Techniques/all_techniques/25_mem0_patterns`, `06_vector_store_memory`, `21_cross_session_memory`; `agents-towards-production/tutorials/agent-memory-with-mem0`, `agent-memory-with-redis` |
| **#2** | **Temporal knowledge-graph memory** (Zep / Graphiti) — facts as `(subject, relation, object, valid_from, valid_to)` | Edges are *closed*, not overwritten: history, multi-hop and "as of date X" all work | Relationships (trainer → gym → area), audits, "what did we believe in March?", temporal reasoning | Extraction cost at write time (LLM or rules); queries are pure graph traversal (~0.03 ms in our run) | `all_techniques/24_graph_memory_graphiti`, `27_zep_memory`, `08_knowledge_graph_memory`, `18_temporal_memory` |
| **#3** | **Consolidation + reflection + forgetting** ("sleep-time" maintenance) | Importance scoring, merging, reflections and decay keep the hot store small and non-stale | Stores that grow forever, noisy logs, tight context budgets, stale-fact complaints | Offline/nightly job (1 batched scoring call + a few reflection calls); retrieval itself unchanged | `all_techniques/14_memory_consolidation`, `16_self_reflection_memory`, `19_forgetting_and_decay`, `28_memory_evaluation` |

All paths above are real directories of `github.com/NirDiamant/Agent_Memory_Techniques` and `github.com/NirDiamant/agents-towards-production` (checked against the GitHub contents API).

> **Run it yourself.** The sibling notebook [04-best-memory-techniques.ipynb](04-best-memory-techniques.ipynb) builds all three techniques on ONE fitness-companion scenario and prints the measured 3-way table (section 9 below). Put your Snowflake PAT in the ONE shared `.env` (copy `.env.example` → `.env`, fill `LLM_API_KEY` = a Snowflake PAT from Snowsight → Profile → Programmatic access tokens, `LLM_MODEL` = the Cortex model). Without a valid PAT the notebook runs end-to-end on clearly-labelled mock/rule fallbacks (and uses `fakeredis` if `REDIS_URL` is not reachable).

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

```text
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

## 3. Technique #1 deep dive — dual-memory, and why Mem0 is the best framework

*(Sections 2–3 are the deep dive of technique **#1**; sections 7 and 8 add #2 and #3; section 9 compares all three.)*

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

## 7. Technique #2 deep dive — temporal knowledge-graph memory (Zep / Graphiti style)

### Intuition

A vector store answers "what is *similar* to this?". It has no notion of **links** ("Alice's trainer works at which gym, and where is that gym?") and no notion of **validity time** ("who was her trainer *in February*?"). A temporal graph stores every fact as an edge `subject —relation→ object` carrying `valid_from` / `valid_to`. When a new fact contradicts an old one, the old edge is **closed** (`valid_to = date`) and a new edge is opened — nothing is overwritten, so history stays queryable. This is the pattern behind Zep's temporal graph (`27_zep_memory`) and Graphiti's bi-temporal edges (`24_graph_memory_graphiti`); `08_knowledge_graph_memory` is the plain-graph baseline and `18_temporal_memory` the time-aware retrieval notebook.

### How it works, step by step

1. **Extract** triples from each utterance — rules (regexes) as the always-available fallback, or an LLM returning JSON `[{"subject","relation","object"}]` (in the notebook: `llm_chat(...)` on Snowflake Cortex when `USE_LIVE_LLM`, each call falling back to the rules on error).
2. **Supersede** — for *functional* relations (one current value: trainer, diet, cardio, goal, works_at …) close the open edge with a different object, then add the new edge with `valid_from = date`.
3. **Plan the question** — pick the start node, the relation path (e.g. `trainer → works_at → located_in`) and an optional `as_of` date (production: let the LLM emit this plan).
4. **Traverse** the edges valid at `as_of` (half-open interval `valid_from <= as_of < valid_to`; `as_of=None` = still-open edges) and hand the edge lines to the LLM as context.
5. **Persist** the edge list (the notebook stores it as one JSON string in Redis and reloads it into a new object to prove cross-session memory).

### Runnable sketch (~35 lines, networkx only)

```python
import networkx as nx

FUNCTIONAL = {"trainer", "diet", "cardio", "goal", "works_at", "located_in"}

class TemporalKG:
    """Facts are edges with valid_from / valid_to; contradictions CLOSE the old edge."""
    def __init__(self):
        self.g = nx.MultiDiGraph()

    def add(self, s, rel, o, date):
        for _, v, d in list(self.g.out_edges(s, data=True)):
            if d["rel"] == rel and d["valid_to"] is None:      # an open edge of the same slot
                if v == o:
                    return                                      # duplicate fact
                if rel in FUNCTIONAL:
                    d["valid_to"] = date                        # supersession: close, never delete
        self.g.add_edge(s, o, rel=rel, valid_from=date, valid_to=None)

    def at(self, s, rel, as_of=None):
        for _, v, d in self.g.out_edges(s, data=True):
            if d["rel"] != rel:
                continue
            open_now = d["valid_to"] is None
            if (as_of is None and open_now) or (
                as_of is not None and d["valid_from"] <= as_of and (open_now or as_of < d["valid_to"])):
                yield v, d

    def walk(self, start, path, as_of=None):
        """Multi-hop: follow a relation path hop by hop."""
        frontier, lines = [start], []
        for rel in path:
            nxt = []
            for node in frontier:
                for v, d in self.at(node, rel, as_of):
                    lines.append(f"{node} -{rel}-> {v} [{d['valid_from']}..{d['valid_to'] or 'now'}]")
                    nxt.append(v)
            frontier = nxt
        return lines

kg = TemporalKG()
for fact in [("Alice", "trainer", "Ravi", "2026-01-05"), ("Ravi", "works_at", "FitHub", "2026-01-05"),
             ("FitHub", "located_in", "Baner", "2026-01-05"), ("Alice", "trainer", "Meera", "2026-03-01"),
             ("Meera", "works_at", "AquaFit", "2026-03-01"), ("AquaFit", "located_in", "Kothrud", "2026-03-01")]:
    kg.add(*fact)
path = ["trainer", "works_at", "located_in"]
print(kg.walk("Alice", path, "2026-02-01"))   # -> Ravi / FitHub / Baner  (as-of, multi-hop)
print(kg.walk("Alice", path))                 # -> Meera / AquaFit / Kothrud  (now)
```

### Pitfalls

- **Extraction errors poison the graph** — one wrong triple becomes a confident wrong edge; validate relations against an allow-list (the notebook keeps only relations in `FUNCTIONAL`) and keep the source episode id on each edge.
- **Entity resolution** — "Meera", "my trainer Meera" and "coach M." must map to one node, or traversal breaks (Graphiti dedups entities with embeddings + LLM).
- **Not every relation is functional** — injuries or hobbies can legitimately be many-valued; closing the old edge would lose facts. Model cardinality per relation.
- **Bi-temporal gap** — our sketch stores only *valid* time; Graphiti also records *ingestion* time so you can answer "what did we believe back then?".
- **Planner brittleness** — the rule planner needs the question to mention the relation; an LLM planner is more flexible but adds latency and its own errors.
- **Fuzzy questions** — "anything similar to this bug report?" is a vector job; keep an embedding index on node/edge text for hybrid use.

### Evaluation

Run the *same* questions as the other techniques and score: **accuracy** (gold present and no stale value), **stale-rate**, **precision** (share of returned edge lines that matter), latency and edge count. In our notebook run (30-utterance stream, 12 questions) the graph answered **12/12**, with stale-rate 0.00 and precision 1.00, and was the only technique that handled the 3 *as-of* questions (see section 9). Check also **extraction recall** (did every durable fact become a triple?) and **supersession correctness** (is exactly one open edge left per functional slot?).

---

## 8. Technique #3 deep dive — consolidation + reflection + forgetting ("sleep-time" maintenance)

### Intuition

Techniques #1 and #2 mostly *add* memories. Left alone, a store accumulates duplicates, chit-chat, workout logs and stale values; precision drops and the same fact keeps being re-injected. Human memory fixes this during sleep: it **scores** what matters, **merges** repeats, **overwrites** contradictions, **abstracts** episodes into general knowledge (reflection) and **forgets** the rest. The course covers the pieces separately — `14_memory_consolidation` (merge/dedup/promote), `16_self_reflection_memory` (distil episodes into durable memories), `19_forgetting_and_decay` (decay ranks down, pruning bounds growth) — and `28_memory_evaluation` shows how to prove the maintenance helped.

### How it works, step by step

1. **Importance scoring** — each entry gets a 0–1 score: an LLM batch call in live mode ("rate 0–10"), or a heuristic in mock mode (durable slot fact 0.9, numeric log 0.4, chit-chat 0.05).
2. **Merge duplicates** — normalise text and keep the newest copy of exact repeats (production: add near-duplicate merging by cosine).
3. **Contradiction sweep** — keep the newest value per `(subject, relation)` slot, **pin** it (decay can never delete current state), retire older values, then **cascade one hop**: retire entries that still mention a retired value (old running logs, "Ravi works at FitHub").
4. **Reflection** — cluster low-level episodes (≥ 3 of the same kind) and write ONE semantic memory ("Pattern: Alice logged swimming 7 times …", LLM sentence in live mode, extractive in mock mode) plus ONE procedural memory ("Routine: ~1 session per week"); retire the source logs.
5. **Decay + prune** — `retention = importance · 0.5^(age_days / half_life)`; retire unpinned entries below a floor (the notebook: `half_life = 60` days, `floor = 0.12`). Retired entries move to an **archive** (audit trail), never to the retriever.
6. **Evaluate before vs after** on the same questions — precision/recall, stale-rate, store size.

### Runnable sketch (~40 lines, no dependencies)

```python
import math, datetime as dt, re

TODAY = "2026-04-15"
def age(d):  return (dt.date.fromisoformat(TODAY) - dt.date.fromisoformat(d)).days

def maintain(mem, half_life=60.0, floor=0.12, min_cluster=3):
    """mem: list of {"date","text","importance","pinned"} -> (hot, archive)."""
    hot, archive = [], []
    # 1) importance: slot facts matter, chit-chat does not, numeric logs are in between
    for m in mem:
        slot = re.match(r"^\w+'s (\w+) is ", m["text"])
        m["importance"] = 0.9 if slot else 0.05 if re.search(r"\b(thanks|hi|lol)\b", m["text"], re.I) else 0.4
        m["slot"] = slot.group(1) if slot else None
    # 2) merge exact duplicates (keep newest)  3) contradiction sweep: newest value per slot wins
    newest = {}
    for m in sorted(mem, key=lambda x: x["date"]):
        if m["slot"]:
            newest[m["slot"]] = m
    seen = set()
    for m in sorted(mem, key=lambda x: x["date"], reverse=True):
        key = re.sub(r"\W+", " ", m["text"].lower()).strip()
        if key in seen or (m["slot"] and newest[m["slot"]] is not m):
            archive.append(m); continue
        seen.add(key); m["pinned"] = bool(m["slot"]); hot.append(m)
    # 4) reflection: >= min_cluster log episodes of the same activity -> ONE semantic memory
    logs = [m for m in hot if m["text"].startswith("Logged")]
    acts = {m["text"].split()[-1].rstrip(".") for m in logs}
    for act in acts:
        grp = [m for m in logs if m["text"].split()[-1].rstrip(".") == act]
        if len(grp) >= min_cluster:
            hot = [m for m in hot if m not in grp]; archive += grp
            hot.append({"date": max(m["date"] for m in grp), "importance": 0.8, "pinned": False,
                        "text": f"Pattern: Alice logged {act} {len(grp)} times."})
    # 5) decay + prune: retention = importance * 0.5 ** (age / half_life)
    keep = [m for m in hot if m["pinned"] or m["importance"] * 0.5 ** (age(m["date"]) / half_life) >= floor]
    archive += [m for m in hot if m not in keep]
    return keep, archive

stream = [("2026-01-05", "Alice's cardio is running."), ("2026-02-10", "Alice's cardio is swimming."),
          ("2026-02-12", "Logged 30 minutes of swimming."), ("2026-02-16", "Logged 45 minutes of swimming."),
          ("2026-03-02", "Logged 50 minutes of swimming."), ("2026-01-08", "Thanks, that was helpful!"),
          ("2026-01-20", "Thanks, that was helpful!")]
mem = [{"date": d, "text": t, "importance": .5, "pinned": False} for d, t in stream]
hot, arch = maintain(mem)
print(len(mem), "->", len(hot), "hot;", len(arch), "archived"); print([m["text"] for m in hot])
```

### Pitfalls

- **Over-forgetting** — decay + pruning can delete the one fact that matters later; *pin* current-state facts and keep an archive (never hard-delete without an audit trail).
- **Lost history** — after maintenance the hot store only knows the *current* world; as-of questions fail (our table: 1/3), which is exactly why technique #2 exists.
- **Bad importance scores** — an LLM that rates chit-chat 7/10 or a stale heuristic poisons every later step; spot-check scores and keep the rubric in the prompt.
- **Reflection drift** — LLM reflections can hallucinate patterns; keep the source episode ids and re-derive instead of re-summarising summaries.
- **Cascade over-reach** — one-hop cascade is cheap but crude (it archives anything mentioning a retired value); production systems use entity links instead.
- **Cost & timing** — run it as a background/"sleep-time" job (per user, off the request path), not inline on every turn.

### Evaluation

Measure **before vs after maintenance on the same question set** (`28_memory_evaluation`): precision, recall, stale-rate, hot-store size, and keep an eye on the trade-off. In our run (30 utterances, 12 questions) maintenance cut the hot store **30 → 10 items (4.0 → 1.4 KB)**, raised clean accuracy **0.17 → 0.58** and cut the stale-rate **0.58 → 0.17** — but recall also fell **0.75 → 0.58** because history (needed for as-of and the unaided multi-hop questions) left the hot path. Report both numbers; a maintenance job that only improves one metric is an incomplete story.

---

## 9. The measured 3-way comparison and the decision table

### One benchmark, three techniques (from the notebook run)

The notebook feeds ONE dated 30-utterance stream (durable facts, changes — cardio running→swimming, trainer Ravi→Meera, diet vegetarian→vegan, goal lose weight→build muscle — repeats, workout logs and chit-chat) to all three techniques and asks 12 questions: 2 single-fact, 3 multi-hop, 3 as-of-date, 4 stale-fact-avoidance. A question is *correct* when the retrieved context contains every gold string **and** no stale ("forbidden") string. Embedder in this run: sentence-transformers `all-MiniLM-L6-v2`; mock/rule path (no valid Snowflake PAT, so no live LLM calls); `fakeredis`.

| Technique | single-fact | multi-hop | as-of | stale-avoid | **Accuracy** | Stale-rate | Precision | ms / question | Stored items | KB |
|---|---|---|---|---|---|---|---|---|---|---|
| **#1 Dual-memory (Redis, Mem0-style)** | 2/2 | 0/3 | 1/3 | 3/4 | **0.50** | 0.25 | 0.31 | ≈ 13–17 | 10 | 84.4 (incl. embeddings) |
| **#2 Temporal knowledge graph** | 2/2 | 3/3 | 3/3 | 4/4 | **1.00** | 0.00 | 1.00 | ≈ 0.03 | 13 edges (open + closed) | 0.7 |
| **#3 Consolidation (after maintenance)** | 2/2 | 0/3 | 1/3 | 4/4 | **0.58** | 0.17 | 0.25 | ≈ 14 | 10 | 1.4 |
| *ref: #3 raw store (before maintenance)* | 2/2 | 0/3 | 0/3 | 0/4 | 0.17 | 0.58 | 0.39 | ≈ 16 | 30 | 4.0 |

How to read it (honestly):

- **Latency numbers are wall-clock on a CPU laptop** and vary run to run; the ordering (graph traversal ≪ embedding search) is what matters. Technique #1's KB includes the 384-dim embeddings it persists; #2/#3 store text only (#3 embeds on the fly).
- **#1's only stale failure on "now" questions** is the trainer: category-level contradiction detection (foods / routines / goals / injuries) has no category for *trainer*, so *Ravi* and *Meera* both remain. Slot-aware (LLM) conflict resolution — what real Mem0 does — would fix this; the notebook deliberately keeps the rules from Section 5.
- **#3 wins the stale-avoid category** without any graph, but cannot answer as-of questions (history is archived) and, with top-3 lexical/semantic retrieval, cannot assemble multi-hop chains.
- **#2's perfect score depends on the extraction rules matching the sentence shapes** (and a rule planner); with an LLM extractor/planner expect lower, more realistic numbers — measure them with the harness in the notebook.
- The benchmark is tiny and synthetic: use it to understand *which failure mode each technique has*, not to claim absolute accuracy.

### Which of the three should I use?

| Your situation | Use | Why | Do **not** rely on it for |
|---|---|---|---|
| Chat assistant that must recall preferences/goals across sessions, fuzzy questions, cheap to run | **#1 Dual-memory** | Hybrid retrieval + update-on-contradiction + cross-session out of the box | Multi-hop chains, "as of" questions, relations without an entity category |
| Questions about relationships or history: "which gym does my trainer work at?", "what diet was I on in February?", audit/compliance | **#2 Temporal KG** | Closed edges keep history; traversal is exact and ~free at query time | Fuzzy similarity ("anything like this bug?"), noisy free-text without a reliable extractor |
| Memory that grows without bound, noisy logs, context budget pressure, "the agent keeps citing old facts" | **#3 Consolidation / reflection / forgetting** | Smaller, fresher, more precise hot store; reflections turn logs into reusable knowledge | History/as-of queries (it archives them), multi-hop |
| Real production system | **All three, layered**: #1 as the always-on retrieval layer, #2 as a graph overlay for relational/temporal queries, #3 as the nightly maintenance job over both | They fix different failure modes and compose | — |

One-sentence rule: **vectors for similarity, graphs for structure and time, maintenance for hygiene.**

---

## 10. Interview corner

**"Buffer vs summary vs vector memory — which should you use?"**
Buffers are verbatim but unbounded; summaries are bounded but lossy; vector memory is durable and searchable but drops exact wording and needs retrieval machinery. Production answer: **dual/hierarchical** — a token-budgeted short-term layer (sliding window → summary buffer, with compaction) *plus* a vector-backed long-term store; summaries bridge the two so nothing evicted from the window is lost outright.

**"Mem0 vs Zep vs Letta/MemGPT?"**
Mem0 = background, self-improving memory: auto-extract, hybrid vector+keyword+entity search, update-on-contradiction, per-user scope — pick it when you want the store to maintain itself. Zep = temporal knowledge-graph memory with dialog classification and subgraph retrieval — pick it for relational/temporal questions. Letta/MemGPT = memory-as-tools the model calls, with core vs archival memory — pick it when the *agent* should explicitly drive what it remembers. They compose: e.g., Letta-style tool-calling on top of Mem0 extraction.

**"Episodic vs semantic vs procedural memory?"**
Episodic — specific past events with time/place ("last week Alice said X during the review"): time-boxed, retrieved when history matters. Semantic — distilled facts ("Alice prefers Mediterranean food"): current truth, used for grounding. Procedural — how-to knowledge ("on call, first check the runbook, then page the on-call") (11): skills/instructions that shape behavior rather than facts. The course's 09 / 10 / 11 notebooks; LongMemEval's *temporal reasoning* and *knowledge update* tests target exactly the episodic-vs-semantic boundary.

**"How do you stop memory going stale or contradicting itself?"**
Three moves: (1) **update-on-contradiction** — when new input conflicts with a stored memory, rewrite, don't append (Mem0's add pipeline does this); (2) **consolidation** — merge and dedup near-duplicates, promote/pin what's used, so the store stays consistent (14); (3) **decay + TTL + validation** — age facts out, expire them, and validate retrieval before injection (19, 30). Then *prove it* — measure contradiction rate and staleness (28), and test `knowledge update` + `abstention` on LongMemEval.

**"Why a temporal knowledge graph instead of just more vector memory? When does it lose?" (#2)**
A vector store has no notion of links or validity time: it returns "vegetarian" *and* "vegan" with similar scores and cannot chain trainer → gym → area. A temporal graph closes the old edge on contradiction (`valid_to`), so "as of 2026-02-01" and multi-hop traversal are exact (12/12 in our notebook run vs 6/12 for dual-memory). It loses on fuzzy similarity, on noisy text without reliable extraction (one bad triple = one confident wrong edge) and on entity resolution (Meera vs "my trainer"). Hence: graph overlay on top of a vector store, not instead of it.

**"What does 'bi-temporal' mean and why do Graphiti/Zep care?" (#2)**
Each edge has **valid time** (when it was true in the world) and **ingestion time** (when the agent learned it). Valid time answers "what was true on date X?"; ingestion time answers "what did we believe at that time?" — essential for audits and for correcting facts learned late (e.g. "actually she switched trainers in March" told in April).

**"Explain consolidation, reflection and forgetting — what does each buy you?" (#3)**
Consolidation = merge duplicates, resolve contradictions, promote what is used (`14`). Reflection = distil many episodes into a few semantic/procedural memories ("swims ~1×/week") instead of retrieving 7 log lines (`16`). Forgetting = decay ranks down, pruning bounds growth, pinning protects current-state facts (`19`). Together they shrink the hot store (30 → 10 items in our run), cut the stale-rate (0.58 → 0.17) and raise precision — at the price of history and some recall.

**"How would you evaluate that your maintenance job helped and did not hurt?" (#3)**
Fix a question set covering single-fact, multi-hop, as-of and stale-avoidance, run it **before and after** maintenance on the same store, and compare precision, recall, stale-rate and size (`28`). A real improvement raises accuracy and shrinks the store; watch recall — if it falls, you pruned or archived something you still needed (in our run: as-of and multi-hop lost their history). Add a canary set of "must-keep" facts that must survive every run.

**"You can only build ONE of the three first — which and why?"**
\#1 for almost every product: lowest effort, covers the common "remember my preferences" case, and gives the retrieval layer the others plug into. Add #3 as soon as the store grows or users complain about stale facts, and #2 when the product needs relations or time travel (CRM-like agents, compliance, long-running projects). Never ship #3 without an archive and a canary set.

**"What are the trade-offs between the three?"**
Cost: #1 pays an extraction call per turn plus an embedding per query; #2 pays extraction at write time but queries are almost free; #3 pays a periodic batch job. Failure modes: #1 stale facts for relations without a conflict rule and no history; #2 extraction/entity-resolution errors; #3 over-forgetting and lost history. They compose: nightly #3 keeps both #1 and #2 clean.

---

## 11. Sources

All from **github.com/NirDiamant/Agent_Memory_Techniques** — `all_techniques/<NN>_<name>/`:

- Short-term: `01_conversation_buffer_memory`, `02_sliding_window_memory`, `03_summary_memory`, `04_summary_buffer_memory`, `05_token_buffer_memory`
- Long-term: `06_vector_store_memory`, `07_entity_memory`, `08_knowledge_graph_memory`, `09_episodic_memory`, `10_semantic_memory`, `11_procedural_memory`
- Cognitive: `12_working_memory_context_window`, `13_hierarchical_memory_layers`, `14_memory_consolidation`, `15_memory_compaction`, `16_self_reflection_memory`, `17_memory_routing`, `19_forgetting_and_decay`
- Retrieval & multi-agent: `20_memory_retrieval_patterns`, `21_cross_session_memory`, `22_multi_agent_shared_memory`, `23_memory_with_tools`
- Frameworks: `24_graph_memory_graphiti`, `25_mem0_patterns`, `26_letta_memgpt_patterns`, `27_zep_memory`
- Evaluation & production: `28_memory_evaluation`, `29_memory_benchmarks_LoCoMo`, `30_production_memory_patterns`

Technique #2 / #3 sources (all verified directories in `Agent_Memory_Techniques/all_techniques/`): `24_graph_memory_graphiti`, `27_zep_memory`, `08_knowledge_graph_memory`, `18_temporal_memory` (temporal graph); `14_memory_consolidation`, `16_self_reflection_memory`, `19_forgetting_and_decay`, `28_memory_evaluation` (maintenance + evaluation). Extra production reference in `agents-towards-production/tutorials`: `ai-memory-with-cognee` (graph-based AI memory). Runnable companion: [04-best-memory-techniques.ipynb](04-best-memory-techniques.ipynb) (this folder; shared `.env` via `course_env.py`).

Companion repos: github.com/NirDiamant/agents-towards-production — `tutorials/agent-memory-with-mem0` (hybrid vector+keyword+entity on mem0 2.x), `tutorials/agent-memory-with-redis` (dual-memory + semantic search); github.com/NirDiamant/GenAI_Agents — `all_agents_tutorials/memory-agent-tutorial.ipynb` (LangMem: semantic, episodic, procedural). Anthropic — *Effective context engineering for AI agents* (the 7 layers).

---

## Study checklist

1. Explain the 6-family / 30-notebook taxonomy and where each of these lives: compaction, consolidation, decay, routing.
2. Walk the short-term ladder (buffer → window → summary → summary buffer → token buffer) and justify the summary buffer default with the fidelity-vs-tokens tradeoff.
3. Argue the headline: why "best" = dual-memory, and why Mem0's auto-extract + hybrid retrieval + update-on-contradiction makes it the top production pick — be able to sketch its add/search/per-user flow from memory.
4. Contrast vector vs knowledge-graph memory with one concrete multi-hop and one temporal query; name what Zep and Graphiti each add.
5. Define the four evaluation metrics (precision, recall, staleness, contradiction) and the two benchmarks (LoCoMo, LongMemEval) — including why *abstention* is a scored capability.
6. **(#2)** Draw a temporal graph for "trainer Ravi → Meera on 2026-03-01", write the supersession rule (close the old edge, open the new one), and answer one multi-hop and one "as of date" query from it; explain valid time vs ingestion time and when the graph loses to vectors.
7. **(#3)** List the six maintenance steps (score → merge → contradiction sweep → reflect → decay/prune → evaluate), the retention formula `importance · 0.5^(age/half_life)`, why current-state facts are pinned, and the recall-vs-staleness trade-off you measure before/after.
8. **All three:** reproduce the decision table (when #1, #2, #3, or all layered) and quote the benchmark pattern — dual-memory 0.50, temporal graph 1.00, consolidated store 0.58 (raw 0.17) accuracy — and *why* each one fails the categories it fails.
9. **Hands-on:** run [04-best-memory-techniques.ipynb](04-best-memory-techniques.ipynb) with your Snowflake PAT in the shared `.env` and compare the live-LLM extraction/reflection numbers with the mock-path numbers above.
