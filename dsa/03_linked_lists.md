# Linked Lists — Complete Interview Guide

## Concept

A **linked list** is a linear data structure where elements (nodes) are stored in non-contiguous memory, each node containing data and a pointer to the next node.

---

## Theory

### Node Structure

```python
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

# Singly linked list: A → B → C → None
# Doubly linked list: None ← A ↔ B ↔ C → None
# Circular: A → B → C → A
```

### Types

| Type | Description | Extra Pointer |
|---|---|---|
| Singly | Each node points to next | None |
| Doubly | Each node points to next and prev | `prev` |
| Circular | Last node points to head | — |

---

## Key Interview Points

- **No random access** — must traverse from head: O(n).
- **Efficient insert/delete at known position** — O(1) if you have the node.
- **Cycle detection** — Floyd's tortoise and hare algorithm.
- **Reverse a linked list** — iterative (3 pointers) or recursive.
- **Dummy head node** — simplifies edge cases (empty list, single node).
- **Two-pointer technique** — find middle, detect cycle, find nth from end.
- Python's `collections.deque` is a doubly linked list.

---

## Complexity

| Operation | Singly LL | Array |
|---|---|---|
| Access by index | O(n) | O(1) |
| Insert at head | O(1) | O(n) |
| Insert at tail | O(n) or O(1) with tail ptr | O(1) amortized |
| Insert at middle | O(n) traverse + O(1) insert | O(n) |
| Delete at head | O(1) | O(n) |
| Delete at tail | O(n) | O(1) |
| Search | O(n) | O(n) |
| Space | O(n) + pointer overhead | O(n) |

---

## Common Mistakes

1. **Not handling empty list** — check `if not head`.
2. **Losing reference to next node** before updating pointer.
3. **Off-by-one in two-pointer** — initialize fast pointer correctly.
4. **Not updating tail pointer** when maintaining it.
5. **Infinite loop** — forgetting to advance pointers.

---

## Algorithm Patterns

### Reverse a Linked List

```python
def reverse_list(head):
    """Iterative reversal. O(n) time, O(1) space."""
    prev = None
    curr = head
    while curr:
        next_node = curr.next   # Save next
        curr.next = prev        # Reverse pointer
        prev = curr             # Move prev forward
        curr = next_node        # Move curr forward
    return prev  # New head

# Recursive version
def reverse_list_recursive(head):
    """O(n) time, O(n) space (call stack)."""
    if not head or not head.next:
        return head
    new_head = reverse_list_recursive(head.next)
    head.next.next = head
    head.next = None
    return new_head
```

### Detect Cycle (Floyd's Algorithm)

```python
def has_cycle(head):
    """Floyd's tortoise and hare. O(n) time, O(1) space."""
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow == fast:
            return True
    return False

def find_cycle_start(head):
    """Find the node where cycle begins."""
    slow = fast = head
    # Phase 1: detect cycle
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow == fast:
            break
    else:
        return None  # No cycle
    # Phase 2: find entry point
    slow = head
    while slow != fast:
        slow = slow.next
        fast = fast.next
    return slow
```

### Find Middle Node

```python
def find_middle(head):
    """Find middle node. O(n) time, O(1) space.
    For even length, returns second middle node."""
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
    return slow
```

### Merge Two Sorted Lists

```python
def merge_two_lists(l1, l2):
    """Merge two sorted linked lists. O(n+m) time, O(1) space."""
    dummy = ListNode(0)
    curr = dummy
    while l1 and l2:
        if l1.val <= l2.val:
            curr.next = l1
            l1 = l1.next
        else:
            curr.next = l2
            l2 = l2.next
        curr = curr.next
    curr.next = l1 or l2
    return dummy.next
```

### Remove Nth Node From End

```python
def remove_nth_from_end(head, n):
    """One-pass solution. O(n) time, O(1) space."""
    dummy = ListNode(0)
    dummy.next = head
    fast = slow = dummy
    # Advance fast by n+1 steps
    for _ in range(n + 1):
        fast = fast.next
    # Move both until fast reaches end
    while fast:
        slow = slow.next
        fast = fast.next
    slow.next = slow.next.next
    return dummy.next
```

### LRU Cache (Doubly Linked List + Hash Map)

```python
from collections import OrderedDict

class LRUCache:
    """O(1) get and put using OrderedDict."""
    def __init__(self, capacity):
        self.capacity = capacity
        self.cache = OrderedDict()
    
    def get(self, key):
        if key not in self.cache:
            return -1
        self.cache.move_to_end(key)  # Mark as recently used
        return self.cache[key]
    
    def put(self, key, value):
        if key in self.cache:
            self.cache.move_to_end(key)
        self.cache[key] = value
        if len(self.cache) > self.capacity:
            self.cache.popitem(last=False)  # Remove LRU (first item)

# Test
lru = LRUCache(2)
lru.put(1, 1)
lru.put(2, 2)
print(lru.get(1))   # 1
lru.put(3, 3)       # Evicts key 2
print(lru.get(2))   # -1 (evicted)
```

---

## Variations

- **Reverse in groups of k** → Iterative with counter
- **Palindrome linked list** → Find middle, reverse second half, compare
- **Intersection of two lists** → Two-pointer with length equalization
- **Flatten multilevel list** → DFS/stack
- **Sort linked list** → Merge sort (O(n log n), O(log n) space)

---

## Practice Questions

### Easy
1. Reverse a linked list.
2. Find the middle of a linked list.
3. Check if linked list is a palindrome.
4. Delete a node given only that node (not head).
5. Merge two sorted linked lists.

### Medium
6. **Remove Nth Node From End of List** (LeetCode #19).
7. **Linked List Cycle II** — find cycle start (LeetCode #142).
8. **Reorder List** — L0→Ln→L1→Ln-1→... (LeetCode #143).
9. **Add Two Numbers** — numbers stored in reverse (LeetCode #2).
10. **Copy List with Random Pointer** (LeetCode #138).
11. **LRU Cache** (LeetCode #146).
12. **Swap Nodes in Pairs** (LeetCode #24).

### Hard
13. **Reverse Nodes in k-Group** (LeetCode #25).
14. **Merge k Sorted Lists** — min-heap (LeetCode #23).
15. **Sort List** — merge sort (LeetCode #148).
