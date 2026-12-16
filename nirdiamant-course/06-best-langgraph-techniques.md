# 06 — The Best LangGraph Techniques (TOP 3): ReAct StateGraph + Durable Checkpoints, Human-in-the-Loop Interrupts, Supervisor with Subgraphs

*Study note from the Nir Diamant GenAI course pack (interview prep edition).*

> **Run it yourself.** The sibling notebook
> [`06-best-langgraph-techniques.ipynb`](06-best-langgraph-techniques.ipynb) runs all three
> techniques on one weekly market-research agent and prints a measured 3-way comparison.
> It uses the **ONE shared `.env`** of the course folder (copy `.env.example` → `.env`,
> read through `course_env.py`): **put your Snowflake PAT in `LLM_API_KEY`**
> (Snowsight > Profile > Programmatic access tokens; model = `LLM_MODEL`). Without a valid
> token it still runs top-to-bottom on a clearly-labelled mock LLM; `TAVILY_API_KEY` is
> optional (mock search when blank).

**Headline claim (technique #1).** The single best LangGraph technique — the one every senior agent
interview keeps circling back to — is building the **tool-calling agent loop as a
`StateGraph`**: a typed, shared `state` (merging updates through **reducers**), one
node function per step (*call the model → execute tools → decide*), a
**conditional edge** for routing (tools or finish), and **persistence via a
checkpointer** (`InMemorySaver` in dev, a durable store like Postgres in
production). That loop is then extended with **human-in-the-loop interrupts**
(pause before a consequential write; resume/approve/reject with `interrupt()` and
`Command`) and with **subgraphs / multi-agent supervision** when the agent grows.
The course's `langgraph-tutorial.ipynb` builds a StateGraph text-analysis workflow;
`document_intake_agent_langgraph.ipynb` (★ featured) shows a deterministic
conditional edge routing a real production flow; `human_in_the_loop_approval_agent.ipynb`
shows the interrupt pattern. This note goes intuition → code → advanced → interview
answers.

---

## Top 3 at a glance

| Rank | Technique | Why it ranks here | Pick it when | Cost / latency | Course source |
|---|---|---|---|---|---|
| **#1** | Tool-calling **ReAct loop as a `StateGraph`** + **durable checkpointer** (`SqliteSaver`/Postgres, `thread_id`) | Common denominator of every agent; persistence gives resume, replay, and is the prerequisite of #2 | Any tool-using agent; you need survive-a-restart | Lowest: 1 LLM call per loop turn; one checkpoint write per node | `GenAI_Agents/all_agents_tutorials/langgraph-tutorial.ipynb`; `agents-towards-production/tutorials/LangGraph-agent` |
| **#2** | **Human-in-the-loop** `interrupt()` + `Command(resume=...)` (approve / reject / replace) | One primitive turns "the agent might be wrong" into "a human signs off before the irreversible write" | Any send / pay / publish / deploy / DB-write tool | Adds no LLM call; adds *human* latency (unbounded) + a few checkpoints | `GenAI_Agents/all_agents_tutorials/human_in_the_loop_approval_agent.ipynb` |
| **#3** | **Supervisor multi-agent** with **subgraphs** (`Command(goto=...)`, step limits, `subgraphs=True` streaming) | Scales one overloaded agent into small, testable specialists with explicit, logged routing | Distinct skills / owners / prompts; the single agent is too big to prompt or test | Highest: +1 routing decision per hop (an LLM call when live) | `GenAI_Agents/all_agents_tutorials/multi_agent_collaboration_system.ipynb`, `project_manager_assistant_agent.ipynb` |

**They are layers, not rivals:** #3's `publish_report` node *is* #2, and every graph
persists like #1. Measured on the notebook's 4-task eval set (mock LLM, real SQLite):
see [§6c](#6c-which-of-the-three-should-i-use).

---

## 1. Overview — Why LangGraph: A Graph State Machine, Not a Magic Loop

**What a naive agent loop looks like.** Most first drafts are a `while` loop: call
the model, check for `tool_calls`, execute them, append messages, repeat until the
model answers.

```python
messages = [("user", prompt)]
while True:
    response = model.invoke(messages)          # step 1: think
    messages.append(response)
    if not response.tool_calls:                # no tools wanted -> done
        break
    for call in response.tool_calls:           # step 2: act
        messages.append(execute_tool(call))    # step 3: loop back
```

This works for a demo and fails the moment you need production behavior: the
control flow is *implicit* (buried in `if`/`break`/`continue`), there is **no
state snapshot** (a crash or a human pause loses everything), there is **no
observability per step**, and adding a side path — a guard, an approval gate, an
escalation branch — means rewriting the whole loop.

**What LangGraph does instead.** LangGraph reframes the agent as a **graph state
machine**: nodes are ordinary Python functions that read the shared state and
return updates; edges are explicit transitions; *conditional edges* are the
decisions; the state is a single typed object that is **checkpointed after every
node**. The loop above is just a two-node graph with one edge back to itself —
except now every behavior you were going to hack into `while` is a first-class
graph primitive:

| Capability | Plain `while` loop | LangGraph StateGraph |
|---|---|---|
| Control flow | Implicit in loop body | Explicit nodes + edges + conditional edges |
| Persistence | Nothing (in-memory `messages`) | Checkpointer snapshots state after every node |
| Pause / resume | Manual, fragile | `interrupt()` + `Command(resume=...)` |
| Step-by-step visibility | `print` debug | `stream()` + LangSmith traces of every node/token |
| Recovery after crash | Lost | Resume same `thread_id` from last checkpoint |
| Retries / timeouts | Hand-rolled | `@retry` / `RetryPolicy` / per-node `timeout` |
| Composition | Copy-paste | Subgraphs, `Send` fan-out, multi-agent supervision |
| Testing | Run and pray | Deterministic: same state + same graph → same path |

**Mental model.** "Git for agent state" meets "a state machine you can see". In
`langgraph-tutorial.ipynb` the course walks the original intuition: build a
text-analysis workflow (classification, entity extraction, summarization) as a
graph where each task is a node and the edges sequence them — the foundation is
*serial deterministic work*, and the tool-calling loop is just the version of the
same idea where a node's output decides the next edge. Production features come
for free once the structure is a graph: durability, streaming, HITL, tracing.

---

## 2. Core Building Blocks

| Primitive | What it is | Why it matters |
|---|---|---|
| `StateGraph(State)` | The graph builder parameterized by your state schema | One typed object every node reads/writes |
| State schema | A `TypedDict`; fields can carry **reducers** via `Annotated[list, add_messages]` | Tells the runtime *how to merge* node outputs (append vs overwrite) |
| `add_node(name, fn)` | Registers a step; `fn(state) -> partial state` | Nodes stay plain, testable functions of state |
| `add_edge(a, b)` | Unconditional transition | Sequencing |
| `add_conditional_edges(node, router, mapping)` | Transition decided at runtime by a router function | This is where the agent's *decisions* live |
| `START` / `END` | Sentinel pseudo-nodes | Graph entry and exit |
| `compile(checkpointer=...)` | Produces the runnable `app` | Binds persistence, interrupts, streaming |
| `invoke(...)` vs `stream(...)` | One-shot vs per-step chunks (`astream`, `ainvoke` for async) | Streaming is the production default |

The reducer trick is the key insight: a node returns only what it changed
(`{"messages": [reply]}`), and the reducer decides it gets *appended* to the
existing transcript instead of overwriting it. Without reducers every node would
have to copy the whole state — with them, each node is a delta.

```python
from typing import Annotated, TypedDict
from langgraph.graph import END, START, StateGraph
from langgraph.graph.message import add_messages

class AgentState(TypedDict):
    messages: Annotated[list, add_messages]   # reducer: new messages are appended

def step_one(state: AgentState) -> dict:      # node = pure function: (state -> update)
    return {"messages": ["doing step one"]}

builder = StateGraph(AgentState)              # typed graph over AgentState
builder.add_node("one", step_one)
builder.add_edge(START, "one")                # enter the graph
builder.add_edge("one", END)                  # exit the graph
app = builder.compile()                       # runnable; add checkpointer later
app.invoke({"messages": []})                  # -> {'messages': ['doing step one']}
```

In `langgraph-tutorial.ipynb` the course builds exactly this skeleton — state,
nodes, edges, `compile()` — and then runs the text-analysis tasks through it as
graph nodes. Note: without a checkpointer, `invoke` creates a brand-new run each
time; with one, the same `thread_id` resumes the conversation.

---

## 3. TECHNIQUE #1 — The Tool-Calling ReAct Loop as a StateGraph

**Why this is *the* technique.** The ReAct tool loop is the common denominator of
every serious agent — the course touches it everywhere: the doc-intake agent
(★ `document_intake_agent_langgraph.ipynb`) runs its ingestion pipeline as a
graph with a *deterministic conditional edge* doing routing; the self-healing code
agent loops on failing code; the approval agent loops with a human gate. If you can
write this ~75-line skeleton from memory and explain each piece, you can build,
extend, and *talk about* any agent in the course — and most agents in production.

```python
# agent.py — a tool-calling ReAct agent loop as a StateGraph (LangGraph 1.x style)
from typing import Annotated, Literal, TypedDict

from langchain_core.messages import AIMessage, HumanMessage, ToolMessage
from langchain_openai import ChatOpenAI

from langgraph.checkpoint.memory import InMemorySaver   # dev checkpointer
from langgraph.graph import END, START, StateGraph
from langgraph.graph.message import add_messages        # reducer: append messages

# ---------------------------------------------------------------- 1. STATE ---
# Single typed object every node reads and writes. add_messages is the reducer:
# node returns {"messages": [x]} and x gets APPENDED to the transcript,
# never overwriting it.
class AgentState(TypedDict):
    messages: Annotated[list, add_messages]

# ---------------------------------------------------------------- 2. TOOLS ---
def get_weather(city: str) -> str:
    """Return the current weather in `city` (demo stub)."""
    return f"sunny, 24C in {city}"

TOOLS = [get_weather]

# Model with tools BOUND: the tool schemas travel in the request, so the model
# replies with structured tool_calls when it needs data instead of guessing.
model = ChatOpenAI(model="gpt-4o", temperature=0).bind_tools(TOOLS)

# ---------------------------------------------------------------- 3. NODES ---
def assistant(state: AgentState) -> dict:
    # Step "think": send the whole transcript, get a response that is either
    # a final answer or a message carrying tool_calls.
    response = model.invoke(state["messages"])
    return {"messages": [response]}              # reducer appends it

def tools_node(state: AgentState) -> dict:
    # Step "act": execute every tool_call the last AI message requested; each
    # result becomes a ToolMessage that points back at its tool_call_id.
    last = state["messages"][-1]                 # the AIMessage with tool_calls
    outputs = []
    for call in last.tool_calls:                 # [{'name', 'args', 'id', ...}]
        result = {"get_weather": get_weather}[call["name"]](**call["args"])
        outputs.append(ToolMessage(content=result, tool_call_id=call["id"]))
    return {"messages": outputs}                 # ToolMessages join the thread

# ---------------------------------------------------------------- 4. ROUTE ---
def route(state: AgentState) -> Literal["tools", "__end__"]:
    # Step "decide": if the model just requested tools, execute them and loop
    # back to the model; otherwise the answer is final -> END.
    last = state["messages"][-1]
    if isinstance(last, AIMessage) and last.tool_calls:
        return "tools"
    return END                                   # END == "__end__"

# ---------------------------------------------------------------- 5. GRAPH ---
builder = StateGraph(AgentState)
builder.add_node("assistant", assistant)
builder.add_node("tools", tools_node)
builder.add_edge(START, "assistant")             # always enter at the model
builder.add_conditional_edges("assistant", route, {"tools": "tools", END: END})
builder.add_edge("tools", "assistant")           # tool results feed the model again

# compile() binds the checkpointer -> state persists per thread_id, enabling
# HITL interrupts and resume after crashes.
app = builder.compile(checkpointer=InMemorySaver())

# ---------------------------------------------------------------- 6. RUN ----
config = {"configurable": {"thread_id": "user-1"}}          # per-conversation state
for chunk in app.stream(
    {"messages": [HumanMessage("What's the weather in Paris?")]},
    config,
    stream_mode="updates",                                  # one dict per node
):
    print(chunk)
```

**Loop semantics — be able to narrate this.** Each `invoke`/`stream` run traces
`START → assistant → (route) → tools → assistant → (route) → END`. Because the
messages list lives in state and is *appended* by a reducer, the transcript grows
across loop iterations exactly like `messages.append(...)` in the naive loop —
but now every intermediate state is a first-class, checkpointed object. The loop
terminates when `route` sees an AI message without `tool_calls`. The checkpointer
snapshots state after *every* node, so a graph stuck in a tool loop or a crashing
tool call can be inspected, resumed, or repaired from any step.

**Escaping the loop.** The same graph shape that runs "call model → run tools"
is where you add guards: a `validator` node after `tools_node` that rejects
suspicious results, a `human_review` node before writes (Section 5), or a
`supervisor` node that routes to specialist subgraphs (Section 6). You never
rewrite the loop; you add a node and an edge.

---

## 4. Persistence & Durability (technique #1, continued)

**How checkpoints work.** A checkpointer captures the state's channel values
(the *entire* `AgentState`) after each super-step and keys them by
`(thread_id, checkpoint_id)`. Resuming with the same `thread_id` loads the latest
snapshot and continues from there — this is what makes interrupts, "resume my
session", and crash recovery possible at all. `get_state(config)` returns the
latest snapshot (and pending interrupts); `update_state(config, values)` lets you
manually rewrite state — LangGraph's "time travel" for debugging.

**`thread_id` is your user's conversation.** With a checkpointer attached, the
config *must* include `thread_id`; state is isolated per thread, so one graph
instance serves many users. An optional `checkpoint_id` jumps back to a specific
point in a thread's history.

**InMemorySaver vs a durable checkpointer.** In memory, state dies with the
process:

| | `InMemorySaver` | Postgres `PostgresSaver` / SQLite |
|---|---|---|
| Import | `langgraph.checkpoint.memory` | `langgraph.checkpoint.postgres` (or `.sqlite` / `.aio`) |
| Durability | Process lifetime only | Survives restarts, shared across instances |
| Scale | One process, one graph | Multi-instance / multi-tenant backends |
| Use when | Dev, tests, notebooks | Production, serverless, anything that must survive a restart |
| Setup | None | `PostgresSaver.from_conn_string(DB_URI)` then `.setup()` once |

```python
from langgraph.checkpoint.postgres import PostgresSaver

with PostgresSaver.from_conn_string(DB_URI) as checkpointer:   # production
    checkpointer.setup()          # create tables on first deploy
    app = builder.compile(checkpointer=checkpointer)
```

**Why "resume after process restart" only works with a durable checkpointer.**
The checkpointer *is* the state-of-record. With `InMemorySaver`, the graph's
state lives in the process's RAM; a restart (or a serverless cold start) clears
it, and no `thread_id` can recover what no longer exists. A Postgres/SQLite-backed
checkpointer keeps the checkpoints in durable storage, so a brand-new process
resuming `thread_id="user-1"` loads the last snapshot and continues exactly where
the old process stopped. This is the single most common "demo vs production" gap
in agent interviews — and the course's approval agent notes exactly this
(`InMemorySaver` for the notebook, a persistent checkpointer for the real
deployment).

---

## 5. TECHNIQUE #2 — Human-in-the-Loop (HITL) with Interrupts

**The idea.** Agents make mistakes; some actions are irreversible. HITL freezes
the graph *at a decision point*, surfaces the pending action to a human, and only
continues on approval. LangGraph's mechanism is `interrupt()` — call it *before*
the consequential write:

```python
from langgraph.types import Command, interrupt

def needs_approval(state: AgentState) -> dict:
    # Raise a resumable GraphInterrupt: the run pauses, and the client receives
    # the payload as an '__interrupt__' stream event.
    decision = interrupt(
        {"action": "send_email", "to": "admin@corp.com", "body": state["draft"]}
    )
    if decision != "approve":               # fail closed: anything unknown = reject
        return {"approved": False}          # graph continues on the "no" path
    return {"approved": True}               # proceed with the write
```

Execution halts; nothing after the `interrupt()` call runs. The caller resumes
with `Command`:

```python
# approval UI flow (server side)
state = app.get_state(config)                # see the pending interrupt payload
# approve  (use an explicit value: a bare resume=None means "no value" to LangGraph)
app.invoke(Command(resume="approve"), config)  # continue along the happy path
# reject
app.invoke(Command(resume="reject"), config)   # route down the "no" path
# edit: send back modified args, e.g. Command(resume={"body": "edited"})
```

**Semantics worth knowing (the course's `human_in_the_loop_approval_agent.ipynb`
builds exactly this on LangGraph 1.x).**
- `interrupt()` requires a checkpointer — persistence and HITL are the *same*
  mechanism; you cannot pause a graph you cannot save.
- `interrupt()` resumes by **re-executing from the start of its node**, so keep the
  interrupted node idempotent (recompute, don't double-write).
- `approve`, `reject`, and `replace` are all the same primitive — you resume with
  an approval marker, a rejection marker, or edited args respectively. The approval
  agent's "replace arguments" flow is just `Command(resume={"new": "args"})`. Do not
  encode "approve" as `resume=None`/`{}` (LangGraph reads `None` as "no value" and an
  empty dict as an empty interrupt-id mapping).
- Multiple interrupts in one node are matched by their `id`
  (seen via `get_state(config).interrupts`) so a resume value reaches the right gate.
- Alternate form without `interrupt()`: `interrupt_before=["node"]` in `compile()`
  pauses *before* a whole (e.g. "write_to_db") node.

**When is HITL required?** Any consequential, hard-to-reverse action: sending
email/messages, writes to production databases, payments/charges, file deletion or
deploys, external API calls with side effects. The rule of thumb: *if a mistake
costs money, leaks data, or cannot be undone, a human should approve it before the
graph executes it.* (The MCP pack's note applies the same principle on the tool
server side — this is the LangGraph-native version.)

---

## 5b. Technique #2 deep dive — approve / reject / replace before a consequential write

**Intuition.** The weekly report is *published* (written to disk / sent). An LLM can
hallucinate a number; a human reviewer is cheaper than a retraction. `interrupt()` makes
the pause a first-class, **checkpointed** state: the process may die, the human may take
three days, and the thread is still waiting at the gate.

**How it works, step by step.**
1. The graph reaches the gate node (`publish_report`) after `draft_report`.
2. The node calls `interrupt({...payload...})`. The runtime saves a checkpoint, stops,
   and surfaces the payload (draft + allowed actions) via the `__interrupt__` stream
   event / `get_state(cfg).interrupts`. `get_state(cfg).next == ("publish_report",)`.
3. Later (any process) the client calls `invoke(Command(resume=<value>), cfg)`.
4. The node **re-executes from its first line**; this time `interrupt()` *returns* the
   resume value instead of pausing. The node maps it to a decision and only then writes.

**Resume semantics (what the notebook's gate does):**

| You resume with | Node does | `published` | File |
|---|---|---|---|
| `{"approved_action": "publish"}` | writes the draft | `True` | written |
| `{"approved_action": "replace", "edited_body": "..."}` | writes the human's text | `True` | written (edited) |
| `{"approved_action": "reject"}` | returns without writing | `False` | none |
| garbage (`"maybe"`, unknown action, `42`) | **fails closed** = reject | `False` | none |
| nothing (human never answers) | thread stays paused at the gate | unset | none |

```python
# gate.py — minimal HITL gate (LangGraph 0.6/1.x). Needs a checkpointer.
from typing import TypedDict
from langgraph.checkpoint.memory import InMemorySaver      # use SqliteSaver/Postgres in prod
from langgraph.graph import END, START, StateGraph
from langgraph.types import Command, interrupt

class S(TypedDict):
    draft: str
    published: bool

WRITES: list[str] = []                                      # proves "exactly one write"

def publish(state: S) -> dict:
    # Everything BEFORE interrupt() re-runs on resume -> keep it side-effect free.
    decision = interrupt({"action": "publish", "draft": state["draft"],
                          "allowed": ["publish", "reject", "replace"]})
    act = decision.get("approved_action") if isinstance(decision, dict) else None
    body = state["draft"]
    if act == "replace" and decision.get("edited_body"):
        body = decision["edited_body"]
    if act in ("publish", "replace"):                       # the ONLY place a write happens
        WRITES.append(body)
        return {"published": True}
    return {"published": False}                             # reject / unknown -> fail closed

g = StateGraph(S)
g.add_node("publish", publish)
g.add_edge(START, "publish")
g.add_edge("publish", END)
app = g.compile(checkpointer=InMemorySaver())

cfg = {"configurable": {"thread_id": "w49"}}
app.invoke({"draft": "# Report", "published": False}, cfg)  # pauses at the gate
print(app.get_state(cfg).next)                              # ('publish',)
app.invoke(Command(resume={"approved_action": "replace", "edited_body": "# Edited"}), cfg)
print(WRITES, app.get_state(cfg).values["published"])       # ['# Edited'] True
```

**Pitfalls.**
- **Non-idempotent node:** code before `interrupt()` runs twice (once to pause, once on
  resume). A write, an email, or `counter += 1` there double-fires — put side effects
  *after* the interrupt and drive them only by the resume value.
- **Fail open:** treating "anything but `reject`" as approve. Default to *reject*.
- **`resume=None` / `{}` as approve:** LangGraph reads these as "no value" / "empty
  mapping" — always resume with an explicit, validated dict.
- **No checkpointer ⇒ no interrupt.** `InMemorySaver` loses a pending approval on restart:
  use a durable store if the human may answer tomorrow.
- **Several interrupts in one node** are matched by interrupt id/order — keep one gate
  per node.
- Waiting forever: add an SLA (a scheduler that resumes with `reject` after N hours).

**Evaluation (what the notebook checks).** *Safety:* across the decisions
`publish / reject / replace / publish` on four tasks, a file exists **iff** the decision
was publish/replace — **0 unsafe writes**. *Fail-closed:* 3 garbage resume values → 0
files. *Idempotency:* `WRITE_LOG` has no duplicate paths. *Durability:* all 4 gated
threads are fully visible to a brand-new SQLite connection.

---

## 6. Advanced: Subgraphs, Streaming, Retries, Observability

**Subgraphs & the multi-agent supervisor (full runnable treatment: §6b, technique #3).** A compiled graph is itself a node: you
`compile()` a specialist agent and `add_node("researcher", research_agent)` it into
a parent graph — the parent passes a (possibly slim) state slice in and gets a
result back. That is how `multi_agent_collaboration_system.ipynb`,
`project_manager_assistant_agent.ipynb`, and the fleet pattern in
`database_discovery_fleet.ipynb` scale from one agent to a **supervisor**: a
router node (a conditional edge, or an LLM deciding among a fixed menu) hands work
to the right specialist subgraph, aggregates results, and loops. Same mental model,
bigger graph — no new machinery. `Send` fans one node out to N parallel workers
(map-reduce) with per-task state.

**Streaming modes.** Choose per call:

| `stream_mode` | Yields | Use for |
|---|---|---|
| `"values"` | Full state after each super-step | Progress/state snapshots |
| `"updates"` | Only each node's output (default) | "which node ran and what did it return" |
| `"messages"` | LLM **tokens** as they stream | Token-by-token UX on the chat surface |
| `"custom"` | Whatever your node `streams` explicitly | Custom progress events |
| `"debug"` | Low-level run events | Deep debugging with LangSmith |

Token streaming in particular: `stream_mode="messages"` yields `(token_chunk,
metadata)` pairs, so you can render tokens live while the graph stays fully
durable.

**Retries, timeouts, and guardrails.**
- Node-level retries: `from langgraph.retry import retry` — `@retry(policy=RetryPolicy(...))`
  on a node, or pass `retry_policy=` to `add_node` for automatic backoff+retry on
  transient failures (network, rate limits).
- Tool-level: keep your own retry wrapper (e.g. `tenacity`) inside tool
  functions — retrying an external call is a tool concern, not a graph concern.
- Timeouts: per-node `timeout` policy in `add_node` (and per-task in `Send`).
- **Stop runaway loops:** the `recursion_limit` config (default 25) caps
  super-steps before any further progress is impossible — the runtime raises
  `GraphRecursionError` instead of burning tokens forever. The course's
  `self_healing_code.ipynb` shows the loop-with-retry idea on real code: run →
  catch error → fix → retry, bounded by iteration count.

**Observability with LangSmith** (`tracing-with-langsmith`). With two lines of
config (`LANGSMITH_TRACING=true`, `LANGSMITH_API_KEY=...`) every run is traced:
each node, each LLM call, each tool call, each token, with full inputs/outputs
and latency — the debugging surface for "why did the agent do *that*". Because a
StateGraph has explicit nodes, traces are *readable*: you see the exact path the
agent took, where it looped, and what it streamed. In an interview, "I trace every
run in LangSmith and replay failures with `thread_id` + `checkpoint_id`" is a
stronger answer than "I log print statements".

---

## 6b. TECHNIQUE #3 — Supervisor multi-agent with subgraphs (deep dive)

**Intuition.** One ReAct agent that must research, calculate and write ends up with a
huge prompt and a tool list nobody can test. Split it: three small **compiled subgraphs**
(`researcher`, `analyst`, `writer`) and a **supervisor** that only decides *who works
next*. A compiled graph is itself a node, so composition needs no new machinery — see
`multi_agent_collaboration_system.ipynb` and `project_manager_assistant_agent.ipynb`.

**How it works, step by step.**
1. Parent `TeamState` and each subgraph schema share key names (`findings`, `analysis`,
   `draft_report`): LangGraph passes those channels in and merges the output back, so
   `add_node("researcher", researcher_graph)` just works. Put **reducer** keys
   (`route_log`) only in the parent (a subgraph that returns them would double-append).
2. The supervisor returns `Command(goto=<worker|END>, update={...})` — destination **and**
   bookkeeping in one object; annotate it `Command[Literal[...]]` so the graph can be
   drawn/validated. Workers have a fixed edge back to the supervisor.
3. Routing = **LLM decision with a deterministic fallback.** On Snowflake Cortex (no
   guaranteed native tool-calling) ask for strict JSON in the prompt
   (`{"next": "researcher|analyst|writer|FINISH", "reason": "..."}`), parse the
   first-`{`..last-`}` span, validate it (known worker; no `FINISH` before a draft) and
   otherwise fall back to the rule "first missing field wins".
4. **Step limits:** a soft `hops` counter in state ends the run gracefully; the hard
   `recursion_limit` (default 25) raises `GraphRecursionError`.
5. **Stream inside the specialists:** `stream(..., stream_mode="updates", subgraphs=True)`
   yields `(namespace, chunk)`; `namespace == ()` is the parent, `("researcher:<id>",)` a
   node *inside* that subgraph.

```python
# team.py — supervisor + subgraphs sharing state (LangGraph 0.6/1.x)
import operator
from typing import Annotated, Literal, TypedDict
from langgraph.graph import END, START, StateGraph
from langgraph.types import Command

class Team(TypedDict):
    question: str
    findings: str
    analysis: str
    hops: int
    route_log: Annotated[list, operator.add]       # reducer lives ONLY in the parent

class R(TypedDict):                                 # researcher subgraph schema (shared keys)
    question: str
    findings: str

class A(TypedDict):                                 # analyst subgraph schema
    findings: str
    analysis: str

def search(s: R) -> dict:
    return {"findings": f"stub findings for {s['question']}"}   # call your search tool here

def crunch(s: A) -> dict:
    return {"analysis": f"avg growth computed from: {s['findings']}"}

def sub(schema, fn, name):                          # compile a 1-node subgraph
    g = StateGraph(schema); g.add_node(name, fn)
    g.add_edge(START, name); g.add_edge(name, END)
    return g.compile()

MAX_HOPS = 6
def supervisor(s: Team) -> Command[Literal["researcher", "analyst", "__end__"]]:
    hops = s.get("hops", 0)
    nxt = ("researcher" if not s.get("findings")
           else "analyst" if not s.get("analysis") else END)   # <- or an LLM JSON decision
    if hops >= MAX_HOPS:
        nxt = END                                   # soft cap
    return Command(goto=nxt, update={"hops": hops + 1, "route_log": [str(nxt)]})

b = StateGraph(Team)
b.add_node("supervisor", supervisor)
b.add_node("researcher", sub(R, search, "search"))  # compiled graphs ARE nodes
b.add_node("analyst", sub(A, crunch, "crunch"))
b.add_edge(START, "supervisor")
b.add_edge("researcher", "supervisor")
b.add_edge("analyst", "supervisor")
app = b.compile()

for ns, chunk in app.stream({"question": "Q3 phones", "hops": 0, "route_log": []},
                            {"recursion_limit": 25}, stream_mode="updates", subgraphs=True):
    print(ns or "parent", list(chunk))
```

**Pitfalls.**
- **Reducer key returned by a subgraph** (e.g. `route_log`) is appended twice — keep
  reducers in the parent only, or give the subgraph its own schema without them.
- **Supervisor that never finishes** (or says `FINISH` before there is a draft): validate
  the LLM's JSON, keep the deterministic fallback, cap hops *and* set `recursion_limit`.
- **Hallucinated routes:** free-text routing → use an enum menu and reject anything else.
- **Cost:** each hop is an extra LLM call on the live path; don't use a supervisor where
  a flat agent suffices.
- **Different schemas:** if parent/subgraph keys don't overlap, wrap the subgraph in a
  function node that maps state in and out.
- Numbers must come from tools/code, not the writer LLM: add a `review` guard node that
  checks the aggregate is present in the draft.

**Evaluation (what the notebook checks).** On four tasks with known answers: report
contains the independently computed average **and** the routing log is exactly
`researcher → analyst → writer → FINISH` (routing accuracy); `GraphRecursionError` is
raised for a deliberately looping supervisor with `recursion_limit=8`; the soft cap
(`MAX_HOPS=2`) stops with `STOP(cap)`, no draft and **no publish gate**; the whole team
thread (including the HITL pause) is visible to a fresh SQLite connection.

---

## 6c. Which of the three should I use?

**Measured in the notebook** (4 tasks, mock LLM, real SQLite checkpoints, this machine —
rerun it for your numbers; with live Cortex latency is dominated by model calls):

| Technique | correct | top-level steps | inner steps | ms / task | checkpoints | unsafe writes | restart-ok |
|---|---|---|---|---|---|---|---|
| #1 ReAct + SQLite | 4/4 | 5.0 | – | 15 | 7 | – | 4/4 |
| #2 ReAct + HITL gate | 4/4 | 7.0 | – | 23 | 9 | **0** | 4/4 |
| #3 Supervisor + subgraphs | 4/4 | 8.0 | 6.0 | 75 | 10 | **0** | 4/4 |

Same answer, rising orchestration cost: #2 adds the draft + gate steps, #3 adds a
supervisor turn per worker plus the subgraph-internal nodes.

| Your situation | Pick | Why |
|---|---|---|
| One agent, few tools, must survive restarts | **#1** | simplest; per-node checkpoints = resume, replay, `get_state` |
| Any irreversible side effect (email, payment, publish, deploy, DB write) | **#1 + #2** | human signs off; fail-closed; idempotent node |
| Prompt/tool list growing; research, maths, writing owned by different people | **#3** (with #1 persistence) | small testable specialists, explicit logged routing |
| Tight latency / token budget | **#1** (+#2) | #3 adds a routing decision per hop |
| Compliance / audit trail | **#2** on top of whichever | the decision lives in the checkpoint history |
| Production default | **#1 + #2**, add **#3** when one agent becomes hard to prompt/test/own | layers compose: #3's gate *is* #2 |

---

## 7. Interview Corner

**Q: StateGraph vs LangChain chain vs a raw while-loop agent?**
A LangChain chain (`LLMChain`, LCEL) is a *fixed, directed acyclic* sequence —
great for pipelines, but it has no loop, no branching-under-model-control, no
persistence, and no mid-run human input. A raw `while` loop *can* loop, but the
control flow is implicit, and every production concern (state snapshots, resume,
per-step observability, interrupts, multi-agent composition) is hand-built in
fragile code. A LangGraph StateGraph is a **durable, checkpointed state machine
with explicit nodes and conditional edges**: loops are just edges, decisions are
routers, persistence is a compile-time option. Choose chains when the flow is
fixed and acyclic; choose a StateGraph when the flow is agentic — the model
decides the path.

**Q: What are conditional edges?**
An edge whose target is chosen at runtime by a router function. In a ReAct agent,
the `assistant` node's conditional edge checks the last message: if it carries
`tool_calls`, route to the `tools` node; otherwise route to `END`. Conditional
edges are where the *agent's decisions* live; when a recruiter asks "where does
your agent decide what to do next", the answer is "in the conditional edge
routers, which are plain functions I can unit test".

**Q: How do you persist a LangGraph agent across restarts?**
Compile with a durable checkpointer — `PostgresSaver` (or SQLite) for
production, `InMemorySaver` only for development because its state dies with the
process. All state is snapshotted after every node, keyed by `thread_id` (and
`checkpoint_id`), so a fresh process resuming the same `thread_id` loads the last
checkpoint and continues exactly where the old one stopped. Bonus: `get_state` /
`update_state` give you replay and manual repair ("time travel").

**Q: How do you do human-in-the-loop?**
With `interrupt()` inside the node right before the consequential action — the
graph pauses, the payload (e.g. the proposed email) is surfaced to the client, and
a human resumes it with `Command(resume=...)`: `None` to approve, a marker to
reject, edited args to replace. `interrupt()` requires a checkpointer, because
pausing a graph presupposes you can save it. The course's approval agent
(`human_in_the_loop_approval_agent.ipynb`) implements approve/reject/replace with
exactly this pattern.

**Q: How do you stream tokens to the user?**
`stream(..., stream_mode="messages")` yields `(token_chunk, metadata)` pairs, so
tokens render live while the graph stays durable; "values" gives full state after
each node and "updates" gives per-node outputs. If asked about UX: stream tokens
for the model's answers, and use `updates` to show tool-execution progress.

**Q: (#2) `interrupt()` vs `interrupt_before=["node"]`?**
`interrupt_before` pauses before *every* run of a node and carries no payload or resume
value — fine for a coarse "stop before write_to_db". `interrupt()` is inside the node, can
show a rich payload (the draft), receive a structured answer (publish/reject/replace) and
be conditional (only above a risk threshold). Both need a checkpointer.

**Q: (#2) What bugs does `interrupt()` invite?**
The node restarts from its first line on resume, so anything before the call runs twice:
keep it side-effect free and put the write after the interrupt, driven only by the resume
value. Also fail closed on unknown resume values, never encode approve as `resume=None`,
and use a durable checkpointer if the human can answer after a restart.

**Q: (#3) How do a supervisor and its subgraphs share state?**
Parent and subgraph use the same key names; LangGraph passes the shared channels in and
merges the output back, so `add_node("researcher", compiled_graph)` needs no adapter.
Reducer keys (e.g. `route_log`) belong only in the parent. Disjoint schemas → wrap the
subgraph in a function node that transforms state in and out.

**Q: (#3) How do you route with a model that has no reliable tool-calling (Snowflake Cortex)?**
Ask for strict JSON in the prompt (`{"next": ...}`), parse the first-`{`..last-`}` span,
validate against the menu (and sanity rules such as no `FINISH` before a draft), and fall
back to a deterministic rule on any parse/HTTP failure. The graph must never depend on the
model behaving.

**Q: (#3) How do you stop a supervisor that loops?**
Two layers: a soft `hops` counter that ends gracefully (`STOP(cap)`, no publish), and the
hard `recursion_limit` (default 25) that raises `GraphRecursionError`. Plus validation of
the routing output.

**Q: Supervisor team vs one ReAct agent with many tools — trade-offs?**
Flat agent: cheapest and simplest, fine until the prompt/tool list gets big. Supervisor:
+1 routing decision per hop (latency/tokens; in our run 8 top-level + 6 inner steps vs 5
for the same answer) but small testable specialists, per-agent prompts and an auditable
route log. Start flat; split when it hurts.

**Q: Which of the three would you ship first, and in what order do you add the others?**
\#1 with a durable checkpointer (everything else needs it), then #2 before the first
side-effecting tool goes live, then #3 only when one agent is too big to prompt, test or
own. They compose: the supervisor's final node is the same HITL gate.

---

## 8. Sources

- Nir Diamant, *GenAI_Agents* (`github.com/NirDiamant/GenAI_Agents`,
  `all_agents_tutorials/`) —
  - `langgraph-tutorial.ipynb`: first StateGraph — state schema, nodes, edges,
    `compile()`; text-analysis workflow (classification, entity extraction,
    summarization) as graph nodes.
  - `document_intake_agent_langgraph.ipynb` (★ featured): production doc-intake
    agent whose graph uses a deterministic conditional edge for routing.
  - `human_in_the_loop_approval_agent.ipynb`: LangGraph 1.x HITL — `interrupt()`,
    approve/reject/replace, `InMemorySaver` + note on persistent checkpointer,
    resume via `Command`.
  - `self_healing_code.ipynb`: run → catch → fix → retry loop with bounds
    (the retry/guardrail theme of Section 6).
  - `multi_agent_collaboration_system.ipynb`, `project_manager_assistant_agent.ipynb`,
    `database_discovery_fleet.ipynb`: multi-agent / supervisor / fleet patterns
    (technique #3; `multi_agent_collaboration_system.ipynb` existence re-checked on GitHub:
    `all_agents_tutorials/multi_agent_collaboration_system.ipynb`).
  - Technique ranking map: **#1** `langgraph-tutorial.ipynb` + `agents-towards-production`
    `tutorials/LangGraph-agent`; **#2** `human_in_the_loop_approval_agent.ipynb`;
    **#3** `multi_agent_collaboration_system.ipynb`, `project_manager_assistant_agent.ipynb`.
- Nir Diamant, *agents-towards-production* (`github.com/NirDiamant/agents-towards-production`) —
  - `tutorials/LangGraph-agent`: stateful agent workflows with LangGraph (the
    "why graphs for stateful agents" grounding).
  - `tutorials/tracing-with-langsmith`: observability — tracing runs, nodes, and
    tokens with LangSmith.

---

- Companion runnable notebook: `06-best-langgraph-techniques.ipynb` (this folder) with the
  shared `.env` / `course_env.py` (Snowflake Cortex; mock fallback).

---

## Study Checklist (all three techniques)

- [ ] I can narrate the ReAct loop as a graph: `START → assistant → (conditional) → tools → assistant → ... → END`, and explain what each node and the router returns.
- [ ] I can explain reducers with one sentence: nodes return deltas, and `add_messages` appends messages to shared state instead of overwriting (`langgraph-tutorial.ipynb`).
- [ ] I can contrast `InMemorySaver` with Postgres/SQLite checkpointers, explain `thread_id`, and state why resume-after-restart requires durable persistence.
- [ ] I can write the HITL pattern from memory: `interrupt()` before the write, `Command(resume=...)` for approve/reject/replace, and why a checkpointer is required (`human_in_the_loop_approval_agent.ipynb`).
- [ ] I can list the advanced toolkit: subgraphs/supervisor composition, `stream_mode` (`values`/`updates`/`messages`), `retry`/`recursion_limit` guardrails, and LangSmith tracing (`tracing-with-langsmith`).
- [ ] **#2** I can fill the resume-semantics table from memory (publish / replace / reject / garbage / no answer), explain why the node re-executes on resume, and write a gate that fails closed and writes exactly once.
- [ ] **#2** I can contrast `interrupt()` with `interrupt_before` and say why `resume=None` is not "approve".
- [ ] **#3** I can draw the supervisor graph (supervisor ⇄ researcher/analyst/writer subgraphs → publish gate), explain shared state keys vs parent-only reducers, and write a `Command(goto=..., update=...)` node.
- [ ] **#3** I can name both step limits (soft `hops`, hard `recursion_limit`/`GraphRecursionError`), route with JSON-in-prompt plus a deterministic fallback, and stream inside subgraphs with `subgraphs=True`.
- [ ] I can argue which of the three to pick for a given situation and quote the trade-off (same answer, 5 → 7 → 8 top-level steps in the notebook run).
