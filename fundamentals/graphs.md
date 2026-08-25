# Graphs — Complete Interview Guide

## Concept

A **graph** is a collection of **vertices (nodes)** connected by **edges**. Graphs model relationships: social networks, road maps, dependency trees, web links.

---

## Theory

### Types of Graphs

| Type | Description |
|---|---|
| Undirected | Edges have no direction (A—B = B—A) |
| Directed (Digraph) | Edges have direction (A→B ≠ B→A) |
| Weighted | Edges have weights/costs |
| Unweighted | All edges equal |
| Cyclic | Contains at least one cycle |
| Acyclic | No cycles (DAG = Directed Acyclic Graph) |
| Connected | Path exists between every pair of vertices |
| Bipartite | Vertices split into two sets; edges only between sets |

### Representations

```python
# Adjacency List (most common — sparse graphs)
graph = {
    0: [1, 2],
    1: [0, 3],
    2: [0, 4],
    3: [1],
    4: [2]
}

# Adjacency Matrix (dense graphs, O(1) edge lookup)
# matrix[i][j] = 1 if edge exists, 0 otherwise
matrix = [
    [0, 1, 1, 0, 0],
    [1, 0, 0, 1, 0],
    [1, 0, 0, 0, 1],
    [0, 1, 0, 0, 0],
    [0, 0, 1, 0, 0]
]

# Edge List (simple, used in Kruskal's)
edges = [(0,1), (0,2), (1,3), (2,4)]
```

### Space Complexity

| Representation | Space | Edge Lookup | Add Edge |
|---|---|---|---|
| Adjacency List | O(V + E) | O(degree) | O(1) |
| Adjacency Matrix | O(V²) | O(1) | O(1) |
| Edge List | O(E) | O(E) | O(1) |

---

## Key Interview Points

- **BFS** → shortest path in unweighted graph, level-order traversal.
- **DFS** → cycle detection, topological sort, connected components, path finding.
- **Dijkstra** → shortest path in weighted graph (non-negative weights).
- **Bellman-Ford** → shortest path with negative weights, detects negative cycles.
- **Union-Find** → connected components, cycle detection in undirected graphs.
- **Topological Sort** → ordering of tasks with dependencies (DAG only).
- Always clarify: directed/undirected? weighted? can have cycles?

---

## Complexity

| Algorithm | Time | Space |
|---|---|---|
| BFS | O(V + E) | O(V) |
| DFS | O(V + E) | O(V) |
| Dijkstra (min-heap) | O((V + E) log V) | O(V) |
| Bellman-Ford | O(V × E) | O(V) |
| Floyd-Warshall | O(V³) | O(V²) |
| Topological Sort | O(V + E) | O(V) |
| Kruskal's MST | O(E log E) | O(V) |
| Prim's MST | O((V + E) log V) | O(V) |

---

## Algorithm Implementations

### BFS (Breadth-First Search)

```python
from collections import deque

def bfs(graph, start):
    """
    Level-by-level traversal. O(V+E) time, O(V) space.
    Use for: shortest path (unweighted), level-order, bipartite check.
    """
    visited = set([start])
    queue = deque([start])
    order = []
    
    while queue:
        node = queue.popleft()
        order.append(node)
        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)
    return order

def shortest_path_bfs(graph, start, end):
    """Shortest path in unweighted graph."""
    if start == end:
        return [start]
    visited = {start}
    queue = deque([(start, [start])])
    while queue:
        node, path = queue.popleft()
        for neighbor in graph[node]:
            if neighbor == end:
                return path + [neighbor]
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append((neighbor, path + [neighbor]))
    return []  # No path
```

### DFS (Depth-First Search)

```python
def dfs_iterative(graph, start):
    """Iterative DFS. O(V+E) time, O(V) space."""
    visited = set()
    stack = [start]
    order = []
    while stack:
        node = stack.pop()
        if node not in visited:
            visited.add(node)
            order.append(node)
            for neighbor in reversed(graph[node]):  # Reversed for consistent order
                if neighbor not in visited:
                    stack.append(neighbor)
    return order

def dfs_recursive(graph, node, visited=None):
    """Recursive DFS."""
    if visited is None:
        visited = set()
    visited.add(node)
    for neighbor in graph[node]:
        if neighbor not in visited:
            dfs_recursive(graph, neighbor, visited)
    return visited
```

### Cycle Detection

```python
def has_cycle_undirected(graph):
    """Detect cycle in undirected graph using DFS."""
    visited = set()
    
    def dfs(node, parent):
        visited.add(node)
        for neighbor in graph[node]:
            if neighbor not in visited:
                if dfs(neighbor, node):
                    return True
            elif neighbor != parent:  # Back edge (not to parent)
                return True
        return False
    
    for node in graph:
        if node not in visited:
            if dfs(node, -1):
                return True
    return False

def has_cycle_directed(graph):
    """Detect cycle in directed graph using DFS with color marking."""
    WHITE, GRAY, BLACK = 0, 1, 2
    color = {node: WHITE for node in graph}
    
    def dfs(node):
        color[node] = GRAY  # In current DFS path
        for neighbor in graph[node]:
            if color[neighbor] == GRAY:  # Back edge = cycle
                return True
            if color[neighbor] == WHITE and dfs(neighbor):
                return True
        color[node] = BLACK  # Fully processed
        return False
    
    return any(dfs(node) for node in graph if color[node] == WHITE)
```

### Topological Sort

```python
def topological_sort_dfs(graph):
    """DFS-based topological sort. O(V+E) time."""
    visited = set()
    stack = []
    
    def dfs(node):
        visited.add(node)
        for neighbor in graph.get(node, []):
            if neighbor not in visited:
                dfs(neighbor)
        stack.append(node)  # Add after processing all neighbors
    
    for node in graph:
        if node not in visited:
            dfs(node)
    
    return stack[::-1]  # Reverse for topological order

def topological_sort_kahn(graph, in_degree):
    """Kahn's algorithm (BFS-based). Also detects cycles."""
    queue = deque([node for node in graph if in_degree[node] == 0])
    order = []
    
    while queue:
        node = queue.popleft()
        order.append(node)
        for neighbor in graph[node]:
            in_degree[neighbor] -= 1
            if in_degree[neighbor] == 0:
                queue.append(neighbor)
    
    if len(order) != len(graph):
        return []  # Cycle detected
    return order
```

### Dijkstra's Algorithm

```python
import heapq

def dijkstra(graph, start):
    """
    Shortest path from start to all nodes.
    graph: {node: [(neighbor, weight), ...]}
    O((V+E) log V) time.
    """
    dist = {node: float('inf') for node in graph}
    dist[start] = 0
    heap = [(0, start)]  # (distance, node)
    
    while heap:
        d, node = heapq.heappop(heap)
        if d > dist[node]:
            continue  # Outdated entry
        for neighbor, weight in graph[node]:
            new_dist = dist[node] + weight
            if new_dist < dist[neighbor]:
                dist[neighbor] = new_dist
                heapq.heappush(heap, (new_dist, neighbor))
    
    return dist

# Test
graph = {
    'A': [('B', 1), ('C', 4)],
    'B': [('C', 2), ('D', 5)],
    'C': [('D', 1)],
    'D': []
}
print(dijkstra(graph, 'A'))
# {'A': 0, 'B': 1, 'C': 3, 'D': 4}
```

### Union-Find (Disjoint Set Union)

```python
class UnionFind:
    """
    Efficient connected components and cycle detection.
    O(α(n)) ≈ O(1) per operation with path compression + union by rank.
    """
    def __init__(self, n):
        self.parent = list(range(n))
        self.rank = [0] * n
        self.components = n
    
    def find(self, x):
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])  # Path compression
        return self.parent[x]
    
    def union(self, x, y):
        px, py = self.find(x), self.find(y)
        if px == py:
            return False  # Already connected (cycle!)
        if self.rank[px] < self.rank[py]:
            px, py = py, px
        self.parent[py] = px
        if self.rank[px] == self.rank[py]:
            self.rank[px] += 1
        self.components -= 1
        return True
    
    def connected(self, x, y):
        return self.find(x) == self.find(y)
```

---

## Common Graph Problems

### Number of Islands

```python
def num_islands(grid):
    """Count connected components of '1's. O(m*n) time."""
    if not grid:
        return 0
    rows, cols = len(grid), len(grid[0])
    count = 0
    
    def dfs(r, c):
        if r < 0 or r >= rows or c < 0 or c >= cols or grid[r][c] != '1':
            return
        grid[r][c] = '0'  # Mark visited
        dfs(r+1, c); dfs(r-1, c); dfs(r, c+1); dfs(r, c-1)
    
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == '1':
                dfs(r, c)
                count += 1
    return count
```

---

## Practice Questions

### Easy
1. Find if path exists in graph.
2. Number of connected components.
3. Clone a graph.

### Medium
4. **Number of Islands** (LeetCode #200).
5. **Course Schedule** — cycle detection (LeetCode #207).
6. **Course Schedule II** — topological sort (LeetCode #210).
7. **Pacific Atlantic Water Flow** (LeetCode #417).
8. **Rotting Oranges** — multi-source BFS (LeetCode #994).
9. **Word Ladder** — BFS (LeetCode #127).
10. **Network Delay Time** — Dijkstra (LeetCode #743).

### Hard
11. **Alien Dictionary** — topological sort (LeetCode #269).
12. **Critical Connections** — Tarjan's bridges (LeetCode #1192).
13. **Minimum Cost to Connect All Points** — Prim's/Kruskal's (LeetCode #1584).
