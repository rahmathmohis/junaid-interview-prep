# Trees — Complete Interview Guide

## Concept

A **tree** is a hierarchical data structure with a root node and subtrees of children, with no cycles.

---

## Theory

### Terminology

```
        1          ← root
       / \
      2   3        ← internal nodes
     / \   \
    4   5   6      ← leaf nodes

- Height of tree: 2 (longest path from root to leaf)
- Depth of node 5: 2 (distance from root)
- Degree of node 2: 2 (number of children)
- Binary tree: each node has at most 2 children
```

### Types of Binary Trees

| Type | Property |
|---|---|
| Full | Every node has 0 or 2 children |
| Complete | All levels filled except last; last level filled left to right |
| Perfect | All internal nodes have 2 children; all leaves at same level |
| Balanced | Height is O(log n) |
| BST | Left < Root < Right for every node |
| AVL | Self-balancing BST; height difference ≤ 1 |
| Red-Black | Self-balancing BST used in most language libraries |

---

## Key Interview Points

- **Tree traversals** — know all four: inorder, preorder, postorder, level-order.
- **BST property** — inorder traversal of BST gives sorted sequence.
- **Height vs depth** — height is from node to deepest leaf; depth is from root to node.
- **Recursive thinking** — most tree problems have elegant recursive solutions.
- **Base cases** — `if not node: return` is the most common base case.
- **DFS vs BFS** — DFS (recursion/stack) for path problems; BFS (queue) for level-order.

---

## Complexity

| Operation | BST (avg) | BST (worst, skewed) | Balanced BST |
|---|---|---|---|
| Search | O(log n) | O(n) | O(log n) |
| Insert | O(log n) | O(n) | O(log n) |
| Delete | O(log n) | O(n) | O(log n) |
| Traversal | O(n) | O(n) | O(n) |
| Space | O(n) | O(n) | O(n) |

---

## Common Mistakes

1. **Not handling null nodes** — always check `if not node`.
2. **Confusing height and depth**.
3. **Forgetting BST allows duplicates** — clarify with interviewer.
4. **Stack overflow on deep recursion** — consider iterative for very deep trees.
5. **Modifying tree during traversal**.

---

## Algorithm Patterns

### Tree Node

```python
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
```

### Four Traversals

```python
# Inorder: Left → Root → Right (gives sorted order for BST)
def inorder(root):
    if not root:
        return []
    return inorder(root.left) + [root.val] + inorder(root.right)

# Preorder: Root → Left → Right (useful for copying tree)
def preorder(root):
    if not root:
        return []
    return [root.val] + preorder(root.left) + preorder(root.right)

# Postorder: Left → Right → Root (useful for deleting tree)
def postorder(root):
    if not root:
        return []
    return postorder(root.left) + postorder(root.right) + [root.val]

# Level-order (BFS)
from collections import deque
def level_order(root):
    if not root:
        return []
    result, queue = [], deque([root])
    while queue:
        level = []
        for _ in range(len(queue)):
            node = queue.popleft()
            level.append(node.val)
            if node.left: queue.append(node.left)
            if node.right: queue.append(node.right)
        result.append(level)
    return result
```

### Maximum Depth

```python
def max_depth(root):
    """O(n) time, O(h) space where h is height."""
    if not root:
        return 0
    return 1 + max(max_depth(root.left), max_depth(root.right))
```

### Validate BST

```python
def is_valid_bst(root, min_val=float('-inf'), max_val=float('inf')):
    """O(n) time, O(h) space."""
    if not root:
        return True
    if root.val <= min_val or root.val >= max_val:
        return False
    return (is_valid_bst(root.left, min_val, root.val) and
            is_valid_bst(root.right, root.val, max_val))
```

### Lowest Common Ancestor

```python
def lca(root, p, q):
    """LCA of BST. O(h) time, O(h) space."""
    if not root:
        return None
    if p.val < root.val and q.val < root.val:
        return lca(root.left, p, q)
    if p.val > root.val and q.val > root.val:
        return lca(root.right, p, q)
    return root  # root is the LCA

def lca_binary_tree(root, p, q):
    """LCA of general binary tree. O(n) time."""
    if not root or root == p or root == q:
        return root
    left = lca_binary_tree(root.left, p, q)
    right = lca_binary_tree(root.right, p, q)
    if left and right:
        return root  # p and q are in different subtrees
    return left or right
```

### Path Sum

```python
def has_path_sum(root, target):
    """Check if root-to-leaf path sums to target."""
    if not root:
        return False
    if not root.left and not root.right:  # Leaf node
        return root.val == target
    return (has_path_sum(root.left, target - root.val) or
            has_path_sum(root.right, target - root.val))

def all_path_sums(root, target):
    """Find all root-to-leaf paths summing to target."""
    result = []
    def dfs(node, remaining, path):
        if not node:
            return
        path.append(node.val)
        if not node.left and not node.right and remaining == node.val:
            result.append(list(path))
        dfs(node.left, remaining - node.val, path)
        dfs(node.right, remaining - node.val, path)
        path.pop()  # Backtrack
    dfs(root, target, [])
    return result
```

### Diameter of Binary Tree

```python
def diameter_of_binary_tree(root):
    """Longest path between any two nodes. O(n) time."""
    max_diameter = [0]
    
    def height(node):
        if not node:
            return 0
        left_h = height(node.left)
        right_h = height(node.right)
        max_diameter[0] = max(max_diameter[0], left_h + right_h)
        return 1 + max(left_h, right_h)
    
    height(root)
    return max_diameter[0]
```

---

## Variations

- **Serialize/Deserialize** → BFS or preorder with null markers
- **Construct from traversals** → Preorder + inorder uniquely defines tree
- **Trie** → Prefix tree for string problems
- **Segment tree** → Range queries
- **Fenwick tree (BIT)** → Prefix sum queries

---

## Practice Questions

### Easy
1. Maximum depth of binary tree.
2. Symmetric tree (mirror check).
3. Invert a binary tree.
4. Path sum (root to leaf).
5. Count nodes in complete binary tree.

### Medium
6. **Binary Tree Level Order Traversal** (LeetCode #102).
7. **Validate Binary Search Tree** (LeetCode #98).
8. **Lowest Common Ancestor of BST** (LeetCode #235).
9. **Binary Tree Right Side View** (LeetCode #199).
10. **Construct Binary Tree from Preorder and Inorder** (LeetCode #105).
11. **Diameter of Binary Tree** (LeetCode #543).
12. **Kth Smallest Element in BST** (LeetCode #230).
13. **Flatten Binary Tree to Linked List** (LeetCode #114).

### Hard
14. **Binary Tree Maximum Path Sum** (LeetCode #124).
15. **Serialize and Deserialize Binary Tree** (LeetCode #297).
16. **Recover Binary Search Tree** (LeetCode #99).
17. **Count of Smaller Numbers After Self** (LeetCode #315).
