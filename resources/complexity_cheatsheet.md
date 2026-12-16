# Complexity Cheat Sheet & Interview Quick Reference

## Big-O Notation

```text
O(1) < O(log n) < O(n) < O(n log n) < O(n²) < O(n³) < O(2ⁿ) < O(n!)
```

### Growth Rate Comparison (n = 1,000,000)

| Complexity | n=10 | n=100 | n=1,000 | n=1,000,000 |
|---|---|---|---|---|
| O(1) | 1 | 1 | 1 | 1 |
| O(log n) | 3 | 7 | 10 | 20 |
| O(n) | 10 | 100 | 1,000 | 1,000,000 |
| O(n log n) | 33 | 664 | 10,000 | 20,000,000 |
| O(n²) | 100 | 10,000 | 1,000,000 | 10¹² |
| O(2ⁿ) | 1,024 | 10³⁰ | 10³⁰¹ | ∞ |

---

## Data Structure Complexity

### Arrays / Lists

| Operation | Python list | Notes |
|---|---|---|
| Access | O(1) | Direct index |
| Append | O(1) amortized | Occasional O(n) resize |
| Insert at index | O(n) | Shifts elements |
| Delete at index | O(n) | Shifts elements |
| Search (unsorted) | O(n) | Linear scan |
| Search (sorted) | O(log n) | Binary search |
| Sort | O(n log n) | Timsort |

### Hash Table / Dictionary

| Operation | Average | Worst |
|---|---|---|
| Get | O(1) | O(n) hash collision |
| Set | O(1) | O(n) |
| Delete | O(1) | O(n) |
| Search | O(1) | O(n) |
| Space | O(n) | O(n) |

### Linked List

| Operation | Singly | Doubly |
|---|---|---|
| Access by index | O(n) | O(n) |
| Insert at head | O(1) | O(1) |
| Insert at tail | O(n) / O(1)* | O(1)* |
| Insert at middle | O(n) | O(n) |
| Delete at head | O(1) | O(1) |
| Delete at tail | O(n) | O(1)* |
| Search | O(n) | O(n) |

*With tail pointer maintained

### Stack / Queue

| Operation | Stack | Queue | Deque |
|---|---|---|---|
| Push/Enqueue | O(1) | O(1) | O(1) |
| Pop/Dequeue | O(1) | O(1) | O(1) |
| Peek | O(1) | O(1) | O(1) |
| Search | O(n) | O(n) | O(n) |

### Trees

| Operation | BST (avg) | BST (worst) | AVL/Red-Black | Heap |
|---|---|---|---|---|
| Search | O(log n) | O(n) | O(log n) | O(n) |
| Insert | O(log n) | O(n) | O(log n) | O(log n) |
| Delete | O(log n) | O(n) | O(log n) | O(log n) |
| Min/Max | O(log n) | O(n) | O(log n) | O(1) |
| Space | O(n) | O(n) | O(n) | O(n) |

### Graphs

| Operation | Adjacency List | Adjacency Matrix |
|---|---|---|
| Add vertex | O(1) | O(V²) |
| Add edge | O(1) | O(1) |
| Remove vertex | O(V+E) | O(V²) |
| Remove edge | O(E) | O(1) |
| Query edge | O(V) | O(1) |
| Space | O(V+E) | O(V²) |

---

## Algorithm Complexity

### Sorting

| Algorithm | Best | Average | Worst | Space | Stable |
|---|---|---|---|---|---|
| Bubble Sort | O(n) | O(n²) | O(n²) | O(1) | ✅ |
| Selection Sort | O(n²) | O(n²) | O(n²) | O(1) | ❌ |
| Insertion Sort | O(n) | O(n²) | O(n²) | O(1) | ✅ |
| Merge Sort | O(n log n) | O(n log n) | O(n log n) | O(n) | ✅ |
| Quick Sort | O(n log n) | O(n log n) | O(n²) | O(log n) | ❌ |
| Heap Sort | O(n log n) | O(n log n) | O(n log n) | O(1) | ❌ |
| Counting Sort | O(n+k) | O(n+k) | O(n+k) | O(k) | ✅ |
| Radix Sort | O(nk) | O(nk) | O(nk) | O(n+k) | ✅ |
| Tim Sort | O(n) | O(n log n) | O(n log n) | O(n) | ✅ |

### Searching

| Algorithm | Time | Space | Requirement |
|---|---|---|---|
| Linear Search | O(n) | O(1) | None |
| Binary Search | O(log n) | O(1) | Sorted array |
| BFS | O(V+E) | O(V) | Graph |
| DFS | O(V+E) | O(V) | Graph |

### Graph Algorithms

| Algorithm | Time | Space | Use Case |
|---|---|---|---|
| BFS | O(V+E) | O(V) | Shortest path (unweighted) |
| DFS | O(V+E) | O(V) | Cycle detection, topo sort |
| Dijkstra | O((V+E) log V) | O(V) | Shortest path (non-negative weights) |
| Bellman-Ford | O(V·E) | O(V) | Shortest path (negative weights) |
| Floyd-Warshall | O(V³) | O(V²) | All-pairs shortest path |
| Kruskal's MST | O(E log E) | O(V) | Minimum spanning tree |
| Prim's MST | O((V+E) log V) | O(V) | Minimum spanning tree |
| Topological Sort | O(V+E) | O(V) | DAG ordering |

### Dynamic Programming

| Problem | Time | Space |
|---|---|---|
| Fibonacci | O(n) | O(1) optimized |
| 0/1 Knapsack | O(n·W) | O(W) optimized |
| LCS | O(m·n) | O(min(m,n)) optimized |
| LIS | O(n log n) | O(n) |
| Edit Distance | O(m·n) | O(min(m,n)) optimized |
| Coin Change | O(amount·coins) | O(amount) |

---

## Python Built-in Complexity

### List Operations

```python
len(lst)          # O(1)
lst[i]            # O(1)
lst.append(x)     # O(1) amortized
lst.pop()         # O(1)
lst.pop(i)        # O(n)
lst.insert(i, x)  # O(n)
lst.remove(x)     # O(n)
x in lst          # O(n)
lst.sort()        # O(n log n)
lst.reverse()     # O(n)
lst[i:j]          # O(j-i)
lst + lst2        # O(n+m)
lst * k           # O(n*k)
```

### Dict Operations

```python
d[key]            # O(1) avg
d[key] = val      # O(1) avg
del d[key]        # O(1) avg
key in d          # O(1) avg
len(d)            # O(1)
d.keys()          # O(1) — view object
d.values()        # O(1) — view object
d.items()         # O(1) — view object
dict(d)           # O(n) — copy
```

### Set Operations

```python
x in s            # O(1) avg
s.add(x)          # O(1) avg
s.remove(x)       # O(1) avg
s | t             # O(len(s) + len(t)) — union
s & t             # O(min(len(s), len(t))) — intersection
s - t             # O(len(s)) — difference
s <= t            # O(len(s)) — subset check
```

### String Operations

```python
s[i]              # O(1)
s[i:j]            # O(j-i)
s + t             # O(len(s) + len(t))
s * k             # O(len(s) * k)
x in s            # O(n*m) — substring search
s.find(sub)       # O(n*m)
s.split(sep)      # O(n)
sep.join(lst)     # O(n)
s.replace(a, b)   # O(n)
```

---

## Space Complexity Patterns

| Pattern | Space | Example |
|---|---|---|
| Constant | O(1) | Two pointers, in-place sort |
| Logarithmic | O(log n) | Recursive binary search call stack |
| Linear | O(n) | Hash map, recursion on array |
| Linearithmic | O(n log n) | Merge sort auxiliary array |
| Quadratic | O(n²) | 2D DP table |

---

## Interview Time Limits (Rough Guide)

| Complexity | Max n (1 second) |
|---|---|
| O(n!) | n ≤ 11 |
| O(2ⁿ) | n ≤ 25 |
| O(n³) | n ≤ 500 |
| O(n²) | n ≤ 10,000 |
| O(n log n) | n ≤ 1,000,000 |
| O(n) | n ≤ 100,000,000 |
| O(log n) | n ≤ 10^18 |

---

## Problem Pattern → Algorithm Map

| Problem Type | Algorithm/Pattern |
|---|---|
| Find pair summing to X | Two pointers (sorted) or hash map |
| Longest/shortest subarray | Sliding window |
| Range sum queries | Prefix sum |
| Maximum subarray | Kadane's algorithm |
| Shortest path (unweighted) | BFS |
| Shortest path (weighted) | Dijkstra |
| Detect cycle | DFS (directed) or Union-Find (undirected) |
| Task ordering | Topological sort |
| Overlapping subproblems | Dynamic programming |
| Optimization with choices | DP or Greedy |
| Permutations/combinations | Backtracking |
| Balanced parentheses | Stack |
| Merge sorted arrays | Two pointers |
| Find kth largest | Heap or Quickselect |
| Anagram/frequency | Hash map / Counter |
| Prefix matching | Trie |
| Interval problems | Sort + sweep line |
