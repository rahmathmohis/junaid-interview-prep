# 06 — The Best LangGraph Technique: The Tool-Calling Agent Loop as a StateGraph

*Study note from the Nir Diamant GenAI course pack (interview prep edition).*

**Headline claim.** The single best LangGraph technique — the one every senior agent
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

## 3. The Best Pattern: The Tool-Calling ReAct Loop as a StateGraph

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

## 4. Persistence & Durability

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

## 5. Human-in-the-Loop (HITL) with Interrupts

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
    if decision == "reject":
        return {"approved": False}          # graph continues on the "no" path
    return {"approved": True}               # proceed with the write
```

Execution halts; nothing after the `interrupt()` call runs. The caller resumes
with `Command`:

```python
# approval UI flow (server side)
state = app.get_state(config)                # see the pending interrupt payload
# approve
app.invoke(Command(resume=None), config)     # continue along the happy path
# reject
app.invoke(Command(resume="reject"), config) # route down the "no" path
# edit: send back modified args, e.g. Command(resume={"body": "edited"})
```

**Semantics worth knowing (the course's `human_in_the_loop_approval_agent.ipynb`
builds exactly this on LangGraph 1.x).**
- `interrupt()` requires a checkpointer — persistence and HITL are the *same*
  mechanism; you cannot pause a graph you cannot save.
- `interrupt()` resumes by **re-executing from the start of its node**, so keep the
  interrupted node idempotent (recompute, don't double-write).
- `approve`, `reject`, and `replace` are all the same primitive — you resume with
  `None`, a rejection marker, or edited args respectively. The approval agent's
  "replace arguments" flow is just `Command(resume={"new": "args"})`.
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

## 6. Advanced: Subgraphs, Streaming, Retries, Observability

**Subgraphs & the multi-agent supervisor.** A compiled graph is itself a node: you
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
    `database_discovery_fleet.ipynb`: multi-agent / supervisor / fleet patterns.
- Nir Diamant, *agents-towards-production* (`github.com/NirDiamant/agents-towards-production`) —
  - `tutorials/LangGraph-agent`: stateful agent workflows with LangGraph (the
    "why graphs for stateful agents" grounding).
  - `tutorials/tracing-with-langsmith`: observability — tracing runs, nodes, and
    tokens with LangSmith.

---

## 5-Item Study Checklist

- [ ] I can narrate the ReAct loop as a graph: `START → assistant → (conditional) → tools → assistant → ... → END`, and explain what each node and the router returns.
- [ ] I can explain reducers with one sentence: nodes return deltas, and `add_messages` appends messages to shared state instead of overwriting (`langgraph-tutorial.ipynb`).
- [ ] I can contrast `InMemorySaver` with Postgres/SQLite checkpointers, explain `thread_id`, and state why resume-after-restart requires durable persistence.
- [ ] I can write the HITL pattern from memory: `interrupt()` before the write, `Command(resume=...)` for approve/reject/replace, and why a checkpointer is required (`human_in_the_loop_approval_agent.ipynb`).
- [ ] I can list the advanced toolkit: subgraphs/supervisor composition, `stream_mode` (`values`/`updates`/`messages`), `retry`/`recursion_limit` guardrails, and LangSmith tracing (`tracing-with-langsmith`).
