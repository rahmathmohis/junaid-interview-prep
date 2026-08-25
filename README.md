# 🎯 SDE Interview Preparation — Complete Repository

> **Optimized for:** FAANG · Big Tech · Startups · Senior Engineer · Backend SDE interviews

---

## 📑 Table of Contents

| Module | Topics | Files |
|---|---|---|
| [🧱 Fundamentals](#-fundamentals) | Arrays, Strings, Linked Lists, Trees, Graphs, Design Patterns | `fundamentals/` |
| [⚙️ Algorithms](#️-algorithms) | Sorting, Dynamic Programming | `algorithms/` |
| [🏗️ System Design](#️-system-design) | URL Shortener, Rate Limiter, Cache, Chat, News Feed | `system_design/` |
| [🐧 Linux](#-linux) | Processes, Memory, Networking, Shell Scripting | `linux/` |
| [🌿 Git](#-git) | Internals, Branching, Rebase, Hooks, Scenarios | `git/` |
| [🔀 Concurrency](#-concurrency) | Threads, Locks, asyncio, Deadlocks | `concurrency/` |
| [🌐 Networking](#-networking) | OSI, TCP/UDP, HTTP, DNS, REST vs gRPC | `networking/` |
| [🗄️ Databases](#️-databases) | SQL, Indexing, Transactions, NoSQL, Scaling | `databases/` |
| [🐍 Python](#-python) | 60 Q&A, Decorators, GIL, asyncio | `Python/` |
| [💾 DBMS](#-dbms) | 50 Q&A, Normalization, Transactions, NoSQL | `DBMS/` |
| [🔧 OOP](#-oop) | 30 Q&A, SOLID, Design Patterns | `OOPS/` |
| [📊 DSA](#-dsa) | Complete guide + Top 50 problems | `DSA/` |
| [📝 Behavioral](#-behavioral) | STAR method, 20+ questions | `Behavioral Questions/` |
| [📚 Resources](#-resources) | Complexity cheat sheet, study plan | `resources/` |

---

## 🧱 Fundamentals

Core data structures with theory, complexity analysis, patterns, and practice problems.

| File | Topics Covered |
|---|---|
| [`fundamentals/arrays.md`](fundamentals/arrays.md) | Two pointers, sliding window, prefix sum, Kadane's, Dutch flag |
| [`fundamentals/strings.md`](fundamentals/strings.md) | Anagrams, palindromes, KMP, sliding window, compression |
| [`fundamentals/linked_lists.md`](fundamentals/linked_lists.md) | Reversal, cycle detection, merge, LRU cache |
| [`fundamentals/trees.md`](fundamentals/trees.md) | Traversals, BST, LCA, path sum, diameter |
| [`fundamentals/graphs.md`](fundamentals/graphs.md) | BFS, DFS, Dijkstra, Union-Find, topological sort |
| [`fundamentals/design_patterns.md`](fundamentals/design_patterns.md) | Singleton, Factory, Builder, Decorator, Observer, Strategy, Command, SOLID |

---

## ⚙️ Algorithms

| File | Topics Covered |
|---|---|
| [`algorithms/sorting.md`](algorithms/sorting.md) | Merge sort, Quick sort, Heap sort, Counting sort, Timsort |
| [`algorithms/dynamic_programming.md`](algorithms/dynamic_programming.md) | Knapsack, LCS, LIS, Coin Change, Edit Distance, House Robber |

---

## 🏗️ System Design

Each case study includes: requirements, capacity estimation, API design, architecture diagram, database choices, scaling strategy, bottlenecks, and trade-offs.

| File | System | Key Concepts |
|---|---|---|
| [`system_design/url_shortener.md`](system_design/url_shortener.md) | URL Shortener | Base62 encoding, Cassandra, Redis cache, Bloom filter |
| [`system_design/rate_limiter.md`](system_design/rate_limiter.md) | Rate Limiter | Token bucket, sliding window, Redis Lua scripts |
| [`system_design/distributed_cache.md`](system_design/distributed_cache.md) | Distributed Cache | Consistent hashing, LRU/LFU, cache stampede, Redis vs Memcached |
| [`system_design/chat_application.md`](system_design/chat_application.md) | Chat App | WebSockets, Cassandra, Snowflake ID, presence service |
| [`system_design/news_feed.md`](system_design/news_feed.md) | News Feed | Fan-out on write/read, celebrity problem, ranking algorithm |
| [`System Design/System_Design_Interview_Guide.md`](System%20Design/System_Design_Interview_Guide.md) | General Guide | Scalability, load balancing, caching, microservices, CAP theorem |

---

## 🐧 Linux

| File | Topics Covered |
|---|---|
| [`linux/linux_fundamentals.md`](linux/linux_fundamentals.md) | Process management, memory, threads, scheduling, file systems, permissions, networking commands, shell scripting, troubleshooting |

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
| [`git/git_fundamentals.md`](git/git_fundamentals.md) | Object model, branching strategies, merge vs rebase, cherry-pick, stash, reset vs revert, hooks, common interview scenarios |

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
| [`concurrency/concurrency_fundamentals.md`](concurrency/concurrency_fundamentals.md) | GIL, threading, multiprocessing, asyncio, locks, semaphores, deadlocks, thread pools |

---

## 🌐 Networking

| File | Topics Covered |
|---|---|
| [`networking/networking_fundamentals.md`](networking/networking_fundamentals.md) | OSI model, TCP vs UDP, HTTP/HTTPS, DNS, load balancing, WebSockets, REST vs GraphQL vs gRPC, CDN |

---

## 🗄️ Databases

| File | Topics Covered |
|---|---|
| [`databases/databases_fundamentals.md`](databases/databases_fundamentals.md) | SQL patterns, indexing, ACID, MVCC, NoSQL types, SQL vs NoSQL, sharding, connection pooling |

---

## 🐍 Python

**60 Interview Questions** — Basic → Intermediate → Advanced

[View Python Q&A →](Python/Python_Interview_QA.md) | [Notebook →](Python/Python_Interview_QA.ipynb)

**Key Topics:** Decorators, generators, GIL, asyncio, metaclasses, memory management, type hints

---

## 💾 DBMS

**50 Interview Questions** — covering SQL, normalization, transactions, NoSQL

[View DBMS Q&A →](DBMS/DBMS_Interview_QA.md) | [Notebook →](DBMS/DBMS_Interview_QA.ipynb)

---

## 🔧 OOP

**30 Interview Questions** — Four pillars, SOLID, design patterns

[View OOP Q&A →](OOPS/OOP_Concepts_QA.md) | [Notebook →](OOPS/OOP_Concepts_QA.ipynb)

---

## 📊 DSA

**Complete DSA Guide** + Top 50 coding problems

[View DSA Guide →](DSA/DSA_Data_Structures_Guide.md) | [Top 50 Problems →](DSA/Top_50_Coding_Questions.ipynb)

---

## 📝 Behavioral

**STAR Method Guide** with 20+ questions and sample answers

[View Behavioral Guide →](Behavioral%20Questions/Behavioral_Interview_Questions_Guide.md)

---

## 📚 Resources

| File | Description |
|---|---|
| [`resources/complexity_cheatsheet.md`](resources/complexity_cheatsheet.md) | Big-O for all data structures and algorithms, Python built-in complexity, problem pattern map |

---

## 🗂️ Repository Structure

```
junaid-interview-prep/
│
├── README.md                          ← This file
│
├── fundamentals/                      ← Core data structures
│   ├── arrays.md
│   ├── strings.md
│   ├── linked_lists.md
│   ├── trees.md
│   ├── graphs.md
│   └── design_patterns.md
│
├── algorithms/                        ← Algorithm guides
│   ├── sorting.md
│   └── dynamic_programming.md
│
├── system_design/                     ← System design case studies
│   ├── url_shortener.md
│   ├── rate_limiter.md
│   ├── distributed_cache.md
│   ├── chat_application.md
│   └── news_feed.md
│
├── linux/                             ← Linux for SDE interviews
│   └── linux_fundamentals.md
│
├── git/                               ← Git for SDE interviews
│   └── git_fundamentals.md
│
├── concurrency/                       ← Concurrency & multithreading
│   └── concurrency_fundamentals.md
│
├── networking/                        ← Networking fundamentals
│   └── networking_fundamentals.md
│
├── databases/                         ← Database deep dive
│   └── databases_fundamentals.md
│
├── resources/                         ← Quick references
│   └── complexity_cheatsheet.md
│
├── Python/                            ← Python Q&A (original)
│   ├── Python_Interview_QA.md
│   └── Python_Interview_QA.ipynb
│
├── DBMS/                              ← DBMS Q&A (original)
│   ├── DBMS_Interview_QA.md
│   └── DBMS_Interview_QA.ipynb
│
├── OOPS/                              ← OOP Q&A (original)
│   ├── OOP_Concepts_QA.md
│   └── OOP_Concepts_QA.ipynb
│
├── DSA/                               ← DSA guide + notebooks (original)
│   ├── DSA_Data_Structures_Guide.md
│   ├── DSA_Data_Structures_Guide.ipynb
│   ├── Top_50_Coding_Questions.ipynb
│   └── Data_Types_Interview_Notes.md
│
├── System Design/                     ← Original system design guide
│   └── System_Design_Interview_Guide.md
│
├── Behavioral Questions/              ← Behavioral guide (original)
│   └── Behavioral_Interview_Questions_Guide.md
│
├── BankApplication/                   ← OOP demo project
│   ├── account.py
│   ├── bank.py
│   ├── customer.py
│   ├── main.py
│   └── test_bank.py
│
└── backup/                            ← Original snapshot (read-only)
    └── original_snapshot/
```

---

## 📅 Study Plan

### Week 1–2: Data Structures & Algorithms
- **Day 1–3:** Arrays, Strings, Linked Lists (`fundamentals/`)
- **Day 4–6:** Trees, Graphs (`fundamentals/`)
- **Day 7–10:** Sorting, Dynamic Programming (`algorithms/`)
- **Day 11–14:** Top 50 coding problems (`DSA/Top_50_Coding_Questions.ipynb`)

### Week 3: Language & OOP
- **Day 1–5:** Python Q&A (`Python/`)
- **Day 6–10:** OOP Q&A + Design Patterns (`OOPS/`, `fundamentals/design_patterns.md`)

### Week 4: Databases & Systems
- **Day 1–4:** DBMS Q&A + SQL practice (`DBMS/`, `databases/`)
- **Day 5–7:** Networking + Concurrency (`networking/`, `concurrency/`)
- **Day 8–10:** Linux + Git (`linux/`, `git/`)

### Week 5: System Design
- **Day 1–2:** System design framework (`System Design/`)
- **Day 3–5:** URL Shortener, Rate Limiter, Cache (`system_design/`)
- **Day 6–8:** Chat App, News Feed (`system_design/`)
- **Day 9–10:** Mock system design interviews

### Week 6: Behavioral + Mock Interviews
- **Day 1–3:** Behavioral questions + STAR stories (`Behavioral Questions/`)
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
3. Follow the markdown structure: Concept → Theory → Key Points → Complexity → Mistakes → Algorithm → Variations → Practice.

---

*Repository enhanced: 2025 | Optimized for FAANG, Big Tech, and Senior SDE interviews*
