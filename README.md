# 🎯 SDE Interview Preparation — Complete Repository

> **Optimized for:** FAANG · Big Tech · Startups · Senior Engineer · Backend SDE interviews

---

## 📑 Table of Contents

| Module | Topics | Directory |
|---|---|---|
| [📊 DSA](#-dsa) | Arrays, Strings, Linked Lists, Trees, Graphs, Sorting, DP, Design Patterns | `dsa/` |
| [🗄️ Databases](#️-databases) | SQL, DBMS Q&A, Indexing, Transactions, NoSQL, Scaling | `databases/` |
| [🏗️ System Design](#️-system-design) | General Guide + 5 Case Studies | `system_design/` |
| [🐍 Python](#-python) | 60 Q&A, Decorators, GIL, asyncio | `python/` |
| [🔧 OOP](#-oop) | 30 Q&A, SOLID, Design Patterns, Practice | `oop/` |
| [📝 Behavioral](#-behavioral) | STAR method, 20+ questions | `behavioral/` |
| [🐧 Linux](#-linux) | Processes, Memory, Networking, Shell Scripting | `linux/` |
| [🌿 Git](#-git) | Internals, Branching, Rebase, Hooks, Scenarios | `git/` |
| [🔀 Concurrency](#-concurrency) | Threads, Locks, asyncio, Deadlocks | `concurrency/` |
| [🌐 Networking](#-networking) | OSI, TCP/UDP, HTTP, DNS, REST vs gRPC | `networking/` |
| [📚 Resources](#-resources) | Complexity cheat sheet | `resources/` |
| [🏦 BankApplication](#-bankapplication) | OOP demo project | `BankApplication/` |
| [❄️ Snowflake LLM](#️-snowflake-llm) | LLM agent tutorials | `snowflake_llm/` |
| [🎓 Nir Diamant Course](#-nir-diamant-course) | Top-3 RAG, fine-tuning, MCP, memory, prompting, LangGraph techniques (notes + runnable apps) | `nirdiamant-course/` |

> **Convention:** Every topic has a paired `.md` (explanation) + `.ipynb` (runnable code). Read the `.md` for theory, run the `.ipynb` to practice.

---

## 📊 DSA

Data structures, algorithms, and coding patterns — all in one place.

| File | Topics Covered |
|---|---|
| [`dsa/01_arrays.md`](dsa/01_arrays.md) + [`.ipynb`](dsa/01_arrays.ipynb) | Two pointers, sliding window, prefix sum, Kadane's, Dutch flag |
| [`dsa/02_strings.md`](dsa/02_strings.md) + [`.ipynb`](dsa/02_strings.ipynb) | Anagrams, palindromes, KMP, sliding window, compression |
| [`dsa/03_linked_lists.md`](dsa/03_linked_lists.md) + [`.ipynb`](dsa/03_linked_lists.ipynb) | Reversal, cycle detection, merge, LRU cache |
| [`dsa/05_trees.md`](dsa/05_trees.md) + [`.ipynb`](dsa/05_trees.ipynb) | Traversals, BST, LCA, path sum, diameter |
| [`dsa/06_graphs.md`](dsa/06_graphs.md) + [`.ipynb`](dsa/06_graphs.ipynb) | BFS, DFS, Dijkstra, Union-Find, topological sort |
| [`dsa/09_sorting.md`](dsa/09_sorting.md) + [`.ipynb`](dsa/09_sorting.ipynb) | Merge sort, Quick sort, Heap sort, Counting sort, Timsort |
| [`dsa/10_dynamic_programming.md`](dsa/10_dynamic_programming.md) + [`.ipynb`](dsa/10_dynamic_programming.ipynb) | Knapsack, LCS, LIS, Coin Change, Edit Distance, House Robber |
| [`dsa/11_design_patterns.md`](dsa/11_design_patterns.md) + [`.ipynb`](dsa/11_design_patterns.ipynb) | Singleton, Factory, Builder, Decorator, Observer, Strategy, SOLID |
| [`dsa/data_types.md`](dsa/data_types.md) + [`.ipynb`](dsa/data_types.ipynb) | Python data types, typing systems, type hints |
| [`dsa/dsa_complete_guide.md`](dsa/dsa_complete_guide.md) + [`.ipynb`](dsa/dsa_complete_guide.ipynb) | Full DSA reference guide (20 data structures) |
| [`dsa/top_50_problems.ipynb`](dsa/top_50_problems.ipynb) | Top 50 coding problems with solutions |

---

## 🗄️ Databases

SQL, DBMS theory, and database engineering for SDE interviews.

| File | Topics Covered |
|---|---|
| [`databases/databases_fundamentals.md`](databases/databases_fundamentals.md) + [`.ipynb`](databases/databases_fundamentals.ipynb) | SQL patterns, indexing, ACID, MVCC, NoSQL types, sharding, connection pooling |
| [`databases/dbms_interview_qa.md`](databases/dbms_interview_qa.md) + [`.ipynb`](databases/dbms_interview_qa.ipynb) | 50 Q&A: SQL, normalization, transactions, NoSQL (Easy → Hard) |

---

## 🏗️ System Design

Each case study includes: requirements, capacity estimation, API design, architecture, database choices, scaling strategy, bottlenecks, and trade-offs.

| File | System | Key Concepts |
|---|---|---|
| [`system_design/00_system_design_guide.md`](system_design/00_system_design_guide.md) + [`.ipynb`](system_design/00_system_design_guide.ipynb) | General Guide | Scalability, load balancing, caching, microservices, CAP theorem |
| [`system_design/01_url_shortener.md`](system_design/01_url_shortener.md) + [`.ipynb`](system_design/01_url_shortener.ipynb) | URL Shortener | Base62 encoding, Cassandra, Redis cache, Bloom filter |
| [`system_design/02_rate_limiter.md`](system_design/02_rate_limiter.md) + [`.ipynb`](system_design/02_rate_limiter.ipynb) | Rate Limiter | Token bucket, sliding window, Redis Lua scripts |
| [`system_design/03_distributed_cache.md`](system_design/03_distributed_cache.md) + [`.ipynb`](system_design/03_distributed_cache.ipynb) | Distributed Cache | Consistent hashing, LRU/LFU, cache stampede, Redis vs Memcached |
| [`system_design/04_chat_application.md`](system_design/04_chat_application.md) + [`.ipynb`](system_design/04_chat_application.ipynb) | Chat App | WebSockets, Cassandra, Snowflake ID, presence service |
| [`system_design/05_news_feed.md`](system_design/05_news_feed.md) + [`.ipynb`](system_design/05_news_feed.ipynb) | News Feed | Fan-out on write/read, celebrity problem, ranking algorithm |

---

## 🐍 Python

**60 Interview Questions** — Basic → Intermediate → Advanced

| File | Topics Covered |
|---|---|
| [`python/python_interview_qa.md`](python/python_interview_qa.md) + [`.ipynb`](python/python_interview_qa.ipynb) | Decorators, generators, GIL, asyncio, metaclasses, memory management, type hints |

---

## 🔧 OOP

**30 Interview Questions** — Four pillars, SOLID, design patterns

| File | Topics Covered |
|---|---|
| [`oop/oop_concepts_qa.md`](oop/oop_concepts_qa.md) + [`.ipynb`](oop/oop_concepts_qa.ipynb) | Encapsulation, Inheritance, Polymorphism, Abstraction, SOLID, patterns |
| [`oop/practice.ipynb`](oop/practice.ipynb) | OOP practice scratch notebook |

---

## 📝 Behavioral

**STAR Method Guide** with 20+ questions and sample answers

| File | Topics Covered |
|---|---|
| [`behavioral/behavioral_guide.md`](behavioral/behavioral_guide.md) + [`.ipynb`](behavioral/behavioral_guide.ipynb) | STAR method, leadership, conflict, failure, achievement stories |

---

## 🐧 Linux

| File | Topics Covered |
|---|---|
| [`linux/linux_fundamentals.md`](linux/linux_fundamentals.md) + [`.ipynb`](linux/linux_fundamentals.ipynb) | Process management, memory, threads, scheduling, file systems, permissions, networking commands, shell scripting |

**Key Commands Quick Reference:**

```bash
# Process management
ps aux | grep process    # Find process
kill -9 <PID>           # Force kill
top / htop              # Monitor processes

# Memory
free -h                 # Memory usage
vmstat 1 5              # Virtual memory stats

# Disk
df -h                   # Disk space
du -sh /path            # Directory size
lsof -i :8080           # Process on port

# Network
ss -tulnp               # Listening ports
curl -I https://url     # HTTP headers
tcpdump -i eth0         # Capture packets
```

---

## 🌿 Git

| File | Topics Covered |
|---|---|
| [`git/git_fundamentals.md`](git/git_fundamentals.md) + [`.ipynb`](git/git_fundamentals.ipynb) | Object model, branching strategies, merge vs rebase, cherry-pick, stash, reset vs revert, hooks |

**Key Scenarios Quick Reference:**

```bash
# Undo last commit (not pushed)
git reset --soft HEAD~1     # Keep changes staged

# Undo last commit (pushed)
git revert HEAD             # Safe — creates new commit

# Clean up commits before PR
git rebase -i origin/main   # Interactive rebase

# Apply hotfix to multiple branches
git cherry-pick <SHA>

# Recover lost commits
git reflog                  # Find the SHA
git checkout -b recovery <SHA>
```

---

## 🔀 Concurrency

| File | Topics Covered |
|---|---|
| [`concurrency/concurrency_fundamentals.md`](concurrency/concurrency_fundamentals.md) + [`.ipynb`](concurrency/concurrency_fundamentals.ipynb) | GIL, threading, multiprocessing, asyncio, locks, semaphores, deadlocks, thread pools |

---

## 🌐 Networking

| File | Topics Covered |
|---|---|
| [`networking/networking_fundamentals.md`](networking/networking_fundamentals.md) + [`.ipynb`](networking/networking_fundamentals.ipynb) | OSI model, TCP vs UDP, HTTP/HTTPS, DNS, load balancing, WebSockets, REST vs GraphQL vs gRPC, CDN |

---

## 📚 Resources

| File | Description |
|---|---|
| [`resources/complexity_cheatsheet.md`](resources/complexity_cheatsheet.md) + [`.ipynb`](resources/complexity_cheatsheet.ipynb) | Big-O for all data structures and algorithms, Python built-in complexity, problem pattern map |

---

## 🏦 BankApplication

OOP demo project implementing a bank system with accounts, customers, and transactions.

```text
BankApplication/
├── account.py      ← Account class with deposit/withdraw
├── bank.py         ← Bank class managing accounts
├── customer.py     ← Customer class
├── main.py         ← Entry point
└── test_bank.py    ← Unit tests
```

---

## ❄️ Snowflake LLM

LLM agent tutorials using Snowflake Cortex and Redis for memory.

```text
snowflake_llm/
├── agent_memory_tutorial.ipynb          ← Basic agent memory
├── agent_memory_tutorial_tool.ipynb     ← Agent with tools
├── agent_memory_tutorial_tool_new.ipynb ← Updated tool version
├── agent_memory_tutorial_web.ipynb      ← Web-enabled agent
└── travel_agent_redis_snowflake_v2.ipynb ← Travel agent demo
```

---

## 🎓 Nir Diamant Course

**Top 3 techniques for each of six topics** from **Nir Diamant's GenAI course** (RAG_Techniques, GenAI_Agents, Prompt_Engineering, Agent_Memory_Techniques, Agents Towards Production). Every topic = a `.md` study note (theory + interview Q&A) **+** a runnable `.ipynb` production-style app that measures all three techniques side by side. One shared `.env` (Snowflake Cortex LLM, like DeepSeek Harness) powers every notebook.

```text
nirdiamant-course/
├── README.md                          ← Index, top-3 table, .env setup, how to study
├── .env / .env.example / course_env.py← ONE shared env (Snowflake Cortex) + stdlib helper
├── 01-best-rag-techniques.md + .ipynb        ← CRAG · Hybrid fusion + rerank · Self-RAG
├── 02-best-fine-tuning-techniques.md + .ipynb← LoRA · QLoRA · DPO
├── 03-best-mcp-techniques.md + .ipynb        ← stdio servers · Streamable-HTTP + auth · MCP agent gateway
├── 04-best-memory-techniques.md + .ipynb     ← Dual-memory (Redis) · Temporal graph · Consolidation + forgetting
├── 05-best-prompting-techniques.md + .ipynb  ← CoT + self-consistency · Structured output · Dynamic few-shot
└── 06-best-langgraph-techniques.md + .ipynb  ← ReAct StateGraph · HITL interrupts · Supervisor + subgraphs
```

---

## 🗂️ Repository Structure

```text
junaid-interview-prep/
│
├── README.md                          ← This file
│
├── dsa/                               ← Data Structures & Algorithms (merged)
│   ├── 01_arrays.md + .ipynb
│   ├── 02_strings.md + .ipynb
│   ├── 03_linked_lists.md + .ipynb
│   ├── 05_trees.md + .ipynb
│   ├── 06_graphs.md + .ipynb
│   ├── 09_sorting.md + .ipynb
│   ├── 10_dynamic_programming.md + .ipynb
│   ├── 11_design_patterns.md + .ipynb
│   ├── data_types.md + .ipynb
│   ├── dsa_complete_guide.md + .ipynb  ← Full 20-topic reference
│   └── top_50_problems.ipynb
│
├── databases/                         ← Databases & DBMS (merged)
│   ├── databases_fundamentals.md + .ipynb
│   └── dbms_interview_qa.md + .ipynb
│
├── system_design/                     ← System Design (merged)
│   ├── 00_system_design_guide.md + .ipynb
│   ├── 01_url_shortener.md + .ipynb
│   ├── 02_rate_limiter.md + .ipynb
│   ├── 03_distributed_cache.md + .ipynb
│   ├── 04_chat_application.md + .ipynb
│   └── 05_news_feed.md + .ipynb
│
├── python/                            ← Python Q&A
│   ├── python_interview_qa.md
│   └── python_interview_qa.ipynb
│
├── oop/                               ← OOP Q&A + Practice
│   ├── oop_concepts_qa.md
│   ├── oop_concepts_qa.ipynb
│   └── practice.ipynb
│
├── behavioral/                        ← Behavioral Interview Guide
│   ├── behavioral_guide.md
│   └── behavioral_guide.ipynb
│
├── linux/                             ← Linux for SDE interviews
│   ├── linux_fundamentals.md
│   └── linux_fundamentals.ipynb
│
├── git/                               ← Git for SDE interviews
│   ├── git_fundamentals.md
│   └── git_fundamentals.ipynb
│
├── concurrency/                       ← Concurrency & multithreading
│   ├── concurrency_fundamentals.md
│   └── concurrency_fundamentals.ipynb
│
├── networking/                        ← Networking fundamentals
│   ├── networking_fundamentals.md
│   └── networking_fundamentals.ipynb
│
├── resources/                         ← Quick references
│   ├── complexity_cheatsheet.md
│   └── complexity_cheatsheet.ipynb
│
├── BankApplication/                   ← OOP demo project
│   ├── account.py
│   ├── bank.py
│   ├── customer.py
│   ├── main.py
│   ├── test_bank.py
│   └── README.md
│
├── snowflake_llm/                     ← LLM agent tutorials
│   └── *.ipynb
│
└── backup/                            ← Original snapshot (read-only)
    └── original_snapshot/
```

---

## 📅 Study Plan

### Week 1–2: Data Structures & Algorithms
- **Day 1–3:** Arrays, Strings, Linked Lists (`dsa/01_*`, `dsa/02_*`, `dsa/03_*`)
- **Day 4–6:** Trees, Graphs (`dsa/05_*`, `dsa/06_*`)
- **Day 7–10:** Sorting, Dynamic Programming (`dsa/09_*`, `dsa/10_*`)
- **Day 11–14:** Top 50 coding problems (`dsa/top_50_problems.ipynb`)

### Week 3: Language & OOP
- **Day 1–5:** Python Q&A (`python/`)
- **Day 6–10:** OOP Q&A + Design Patterns (`oop/`, `dsa/11_design_patterns.md`)

### Week 4: Databases & Systems
- **Day 1–4:** DBMS Q&A + SQL practice (`databases/`)
- **Day 5–7:** Networking + Concurrency (`networking/`, `concurrency/`)
- **Day 8–10:** Linux + Git (`linux/`, `git/`)

### Week 5: System Design
- **Day 1–2:** System design framework (`system_design/00_system_design_guide.md`)
- **Day 3–5:** URL Shortener, Rate Limiter, Cache (`system_design/01_*` to `03_*`)
- **Day 6–8:** Chat App, News Feed (`system_design/04_*`, `05_*`)
- **Day 9–10:** Mock system design interviews

### Week 6: Behavioral + Mock Interviews
- **Day 1–3:** Behavioral questions + STAR stories (`behavioral/`)
- **Day 4–7:** Full mock interviews (technical + behavioral)
- **Day 8–10:** Review weak areas, final prep

---

## 📈 Progress Tracker

| Topic | Questions | Status |
|---|---|---|
| Python | 60 | ✅ Complete |
| DBMS | 50 | ✅ Complete |
| OOP | 30 | ✅ Complete |
| DSA Theory | Full guide | ✅ Complete |
| DSA Problems | Top 50 | 🔄 Practice ongoing |
| System Design (General) | Full guide | ✅ Complete |
| System Design (Case Studies) | 5 systems | ✅ Complete |
| Linux | Full guide | ✅ Complete |
| Git | Full guide | ✅ Complete |
| Concurrency | Full guide | ✅ Complete |
| Networking | Full guide | ✅ Complete |
| Databases | Full guide | ✅ Complete |
| Design Patterns | 15 patterns | ✅ Complete |
| Behavioral | 20+ questions | ✅ Complete |
| Complexity Cheat Sheet | All structures | ✅ Complete |

---

## 🔥 Interview Day Quick Tips

### Technical Interviews
1. **Clarify** — ask about constraints, edge cases, expected input/output.
2. **Think aloud** — explain your approach before coding.
3. **Start simple** — brute force first, then optimize.
4. **Test** — walk through examples, check edge cases.
5. **Complexity** — always state time and space complexity.

### System Design Interviews
1. **Clarify requirements** — functional and non-functional.
2. **Estimate scale** — DAU, QPS, storage.
3. **Start high-level** — draw the architecture first.
4. **Deep dive** — go deep on the most interesting/challenging component.
5. **Discuss trade-offs** — show you understand the implications of your choices.

### Behavioral Interviews
1. **STAR method** — Situation, Task, Action, Result.
2. **Quantify results** — "reduced latency by 40%", "handled 10M users".
3. **Show ownership** — "I decided to...", not "we decided to...".
4. **Be honest** — about failures; show what you learned.

---

## 🤝 Contributing

Found an error or want to add content?
1. Check the `backup/original_snapshot/` for the original version.
2. Improve the primary files (not the backup).
3. Follow the structure: each topic has a `.md` (explanation) + `.ipynb` (runnable code).
4. Markdown structure: Concept → Theory → Key Points → Complexity → Mistakes → Algorithm → Variations → Practice.

---

*Repository restructured: 2025 | Optimized for FAANG, Big Tech, and Senior SDE interviews*
