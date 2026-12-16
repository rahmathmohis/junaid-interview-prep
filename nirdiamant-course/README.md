# 🎓 Nir Diamant Course — Best Techniques Study Pack

> **One folder, six interview-ready study notes.** The best technique per topic distilled from **Nir Diamant's open-source GenAI course** — `RAG_Techniques`, `GenAI_Agents`, `Prompt_Engineering`, `Agent_Memory_Techniques`, and `Agents Towards Production` (130+ free tutorials).
>
> Each note follows the same recipe: **intuition → code you can run → evaluation → interview corner → sources**.
>
> *Built collaboratively with an agent team (6 parallel writers, one index).*

---

## 📑 What's inside

| # | File | Best technique (headline) | Course source repo |
|---|---|---|---|
| 01 | [`01-best-rag-techniques.md`](01-best-rag-techniques.md) | **Corrective RAG (CRAG)** — the pipeline grades its own retrieval and corrects it (vector + web-search fallback + knowledge refinement); production stack = hybrid/fusion retrieval → reranking → contextual chunk headers → correctness gate | [RAG_Techniques](https://github.com/NirDiamant/RAG_Techniques) |
| 02 | [`02-best-fine-tuning-techniques.md`](02-best-fine-tuning-techniques.md) | **LoRA / QLoRA** (4-bit NF4 + adapters, TRL SFTTrainer + PEFT) — parameter-efficient fine-tuning on a laptop, no API key; fine-tune for *behavior*, RAG for *facts* | [Agents Towards Production](https://github.com/NirDiamant/agents-towards-production) |
| 03 | [`03-best-mcp-techniques.md`](03-best-mcp-techniques.md) | **Small, stateless, well-typed MCP tool servers** (FastMCP) — Tools / Resources / Prompts behind one protocol, strict least-privilege security | [GenAI_Agents](https://github.com/NirDiamant/GenAI_Agents) |
| 04 | [`04-best-memory-techniques.md`](04-best-memory-techniques.md) | **Dual-memory** (short-term buffer with compaction + long-term stores with retrieval), productionized with **Mem0**; Zep/Graphiti knowledge-graph memory for relational reasoning | [Agent_Memory_Techniques](https://github.com/NirDiamant/Agent_Memory_Techniques) |
| 05 | [`05-best-prompting-techniques.md`](05-best-prompting-techniques.md) | **Chain-of-Thought (CoT)** with **Self-Consistency** — sample K reasoning paths, majority-vote the answer; plus structured output, chaining, security, and evaluation-driven optimization | [Prompt_Engineering](https://github.com/NirDiamant/Prompt_Engineering) |
| 06 | [`06-best-langgraph-techniques.md`](06-best-langgraph-techniques.md) | **The tool-calling agent loop as a StateGraph** — typed state + reducers, conditional edges, checkpointer persistence, human-in-the-loop interrupts | [GenAI_Agents](https://github.com/NirDiamant/GenAI_Agents) + [Agents Towards Production](https://github.com/NirDiamant/agents-towards-production) |

---

## 🧭 How to study

1. **Read 05 (prompting) → 01 (RAG) → 04 (memory) → 03 (MCP) → 06 (LangGraph)** — that is the natural build order of an agent: talk to the model well → give it knowledge → let it remember → let it act → orchestrate it.
2. **02 (fine-tuning) is optional but high-value** — read it last; it answers the "why not just fine-tune?" question that shows up in every interview.
3. For each note: read the *headline thesis* block → skim the section headings → **hand-write the code sketch from memory** → do the interview corner out loud → tick the study checklist.

## 🗺️ One-liners to remember

- **Prompt** when the knowledge is already in the model; **RAG** when it's specific/current/private facts; **fine-tune** when you need different *behavior*.
- **CRAG/Self-RAG** is the safety net that stops a bad retrieval from becoming a confident hallucination.
- **LoRA/QLoRA**: `W′ = W + BA` — 3.5% trainable params, 90%+ of the benefit, runs on a laptop.
- **MCP**: one protocol (Tools/Resources/Prompts over JSON-RPC) replaces N×M custom integrations.
- **Memory**: buffer what's recent, summarize what's old, store what matters per user, and let it consolidate.
- **CoT + Self-Consistency** is the cheapest accuracy win available in prompting.
- **LangGraph**: the agent loop is just a state machine — state, nodes, conditional edges, checkpoints.

---

## 🔗 Course materials (official)

| Repo | What it teaches |
|---|---|
| [NirDiamant/RAG_Techniques](https://github.com/NirDiamant/RAG_Techniques) | 42+ RAG notebooks: chunking → retrieval → reranking → self-correcting → graph-based + evaluation |
| [NirDiamant/GenAI_Agents](https://github.com/NirDiamant/GenAI_Agents) | 64 agent implementations across LangGraph, LangChain, AutoGen, PydanticAI + MCP tutorial |
| [NirDiamant/Prompt_Engineering](https://github.com/NirDiamant/Prompt_Engineering) | 22 prompting techniques from basic structures to CoT, self-consistency, and security |
| [NirDiamant/Agent_Memory_Techniques](https://github.com/NirDiamant/Agent_Memory_Techniques) | 30 memory notebooks: buffers, vector/graph stores, cognitive architectures, Mem0/Letta/Zep/Graphiti |
| [NirDiamant/agents-towards-production](https://github.com/NirDiamant/agents-towards-production) | 28 production tutorials: orchestration, memory, fine-tuning, MCP, security, deployment |

---

*Part of [junaid-interview-prep](../README.md). Study checklist per note covers: restate the headline thesis, reproduce the code sketch, name two failure modes, answer the interview corner, and explain the course source it came from.*
