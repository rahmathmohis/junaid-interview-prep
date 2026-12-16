# 🎓 Nir Diamant Course — Top-3 Techniques Study Pack (notes + runnable apps)

> **Six topics × top 3 techniques each.** Distilled from **Nir Diamant's open-source GenAI course** — `RAG_Techniques`, `GenAI_Agents`, `Prompt_Engineering`, `Agent_Memory_Techniques`, `agents-towards-production`.
>
> Every topic ships as a pair: a **`.md` study note** (theory, interview Q&A, sources) and a **`.ipynb` runnable production-style app** (real scenario, every step explained, all three techniques measured side by side).

---

## 📑 The six topics and their top 3

| # | Topic (note · notebook) | 🥇 #1 | 🥈 #2 | 🥉 #3 | Real-time scenario in the notebook |
|---|---|---|---|---|---|
| 01 | RAG · [`.md`](01-best-rag-techniques.md) · [`.ipynb`](01-best-rag-techniques.ipynb) | Corrective RAG (CRAG) | Hybrid fusion (BM25 + dense, RRF) + reranking | Self-RAG | BrightDesk SaaS support assistant (Tavily web fallback) |
| 02 | Fine-tuning · [`.md`](02-best-fine-tuning-techniques.md) · [`.ipynb`](02-best-fine-tuning-techniques.ipynb) | LoRA (SFT with TRL + PEFT) | QLoRA (4-bit NF4) | DPO (preference alignment) | Acme Snacks brand-voice policy chatbot |
| 03 | MCP · [`.md`](03-best-mcp-techniques.md) · [`.ipynb`](03-best-mcp-techniques.ipynb) | Typed stateless FastMCP servers (stdio) | Remote Streamable-HTTP MCP with auth | MCP-native agent loop with a multi-server gateway (Snowflake / AWS MCP configs) | Support-CRM MCP server + real client |
| 04 | Memory · [`.md`](04-best-memory-techniques.md) · [`.ipynb`](04-best-memory-techniques.ipynb) | Dual-memory: buffer + Redis semantic store (Mem0-style) | Temporal knowledge-graph memory (Zep / Graphiti) | Consolidation + reflection + forgetting | Fitness & wellness companion, cross-session |
| 05 | Prompting · [`.md`](05-best-prompting-techniques.md) · [`.ipynb`](05-best-prompting-techniques.ipynb) | Chain-of-Thought + Self-Consistency | Structured output + validate/repair | Few-shot with dynamic example selection | Prompt-strategy eval lab + ticket-triage lab |
| 06 | LangGraph · [`.md`](06-best-langgraph-techniques.md) · [`.ipynb`](06-best-langgraph-techniques.ipynb) | ReAct tool loop as a StateGraph + durable checkpointer | Human-in-the-loop interrupts | Supervisor multi-agent with subgraphs | Weekly market-research agent with human approval |

---

## 🔐 One common `.env` (sourced from Snowflake, like DeepSeek Harness)

All six notebooks read **one** file: [`.env`](.env) in this folder, through the tiny stdlib-only helper [`course_env.py`](course_env.py). LLM calls go to **Snowflake Cortex** through its OpenAI-compatible Chat Completions endpoint — the same way DeepSeek Harness is configured (`provider: snowflake`).

| Variable | Meaning |
|---|---|
| `LLM_PROVIDER` | `openai-compatible` |
| `LLM_BASE_URL` | `https://<account>.snowflakecomputing.com/api/v2/cortex/v1` |
| `LLM_API_KEY` | your Snowflake **Programmatic Access Token** |
| `LLM_MODEL` | Cortex model id (`claude-sonnet-4-6`, `claude-sonnet-4-5`, `claude-haiku-4-5`, …) |
| `TAVILY_API_KEY` | optional — free tier at <https://app.tavily.com>; blank = clearly-labelled mock search |
| `REDIS_URL` | optional — real Redis if reachable, else `fakeredis` (labelled) |

**Setup:** `Copy-Item .env.example .env`, then fill in `LLM_API_KEY` (Snowsight → profile → *Programmatic access tokens*). `.env` is git-ignored; `.env.example` is committed.

**How the notebooks behave:** the first cells call `load_env()` and `llm_ready()`. If Cortex answers a 1-token ping, everything runs **live**; if the token is missing/expired/invalid, each notebook prints the reason and runs its **clearly-labelled mock** path instead — so every notebook always executes top to bottom.

> ⚠️ **Heads-up (verified on this machine):** the Snowflake PAT currently found in the harness config is **rejected by Snowflake** (`Programmatic access token is invalid / expired`). The wiring is correct and reaches the account, but until you paste a fresh PAT into `LLM_API_KEY` the notebooks use their mock fallbacks.

---

## 🧭 How to study

1. **Read in build order:** 05 prompting → 01 RAG → 04 memory → 03 MCP → 06 LangGraph → 02 fine-tuning (optional but high-value; it answers *"why not just fine-tune?"*).
2. For each topic: read the **"Top 3 at a glance"** table → run the notebook → read the **decision table** ("which of the three should I use?") → answer the **Interview corner** out loud → tick the checklist.
3. Hand-write the #1 technique's code sketch from memory, then explain how #2 and #3 differ.

## 🗺️ One-liners to remember

- **Prompt** when the knowledge is already in the model · **RAG** when it's specific/current/private facts · **fine-tune** when you need different *behavior*.
- **RAG:** retrieve well (hybrid + rerank) → grade what you retrieved (CRAG) → decide when to retrieve at all (Self-RAG).
- **Fine-tuning:** LoRA is the default · QLoRA when VRAM is the limit · DPO to shape *preferences* after SFT.
- **MCP:** one protocol for tools — stdio for local, Streamable HTTP + auth for remote, a gateway + allow-list when an agent uses many servers.
- **Memory:** recent turns in a budgeted buffer, durable facts in a store, relationships/time in a graph, and a maintenance job that consolidates and forgets.
- **Prompting:** CoT + self-consistency for reasoning · schemas + repair for machine-readable output · kNN few-shot for classification.
- **LangGraph:** state machine + checkpointer for durability · `interrupt()` for human approval · supervisor + subgraphs when one agent isn't enough.

---

## 🔗 Official course repos

| Repo | What it teaches |
|---|---|
| [RAG_Techniques](https://github.com/NirDiamant/RAG_Techniques) | 42+ RAG notebooks (chunking → fusion → reranking → CRAG/Self-RAG → GraphRAG) + evaluation |
| [GenAI_Agents](https://github.com/NirDiamant/GenAI_Agents) | 64 agent implementations (LangGraph, AutoGen, PydanticAI) + the MCP tutorial |
| [Prompt_Engineering](https://github.com/NirDiamant/Prompt_Engineering) | 22 prompting techniques, from basics to CoT, self-consistency and security |
| [Agent_Memory_Techniques](https://github.com/NirDiamant/Agent_Memory_Techniques) | 30 memory notebooks (buffers, vector/graph stores, Mem0, Letta, Zep, Graphiti) |
| [agents-towards-production](https://github.com/NirDiamant/agents-towards-production) | 28 production tutorials (LangGraph, MCP, memory, fine-tuning, security, deployment) |

---

*Part of [junaid-interview-prep](../README.md). Built with an agent team: six writers for the notes, six builders for the notebooks, six upgraders for top-3 + the shared `.env`, one integrator.*
