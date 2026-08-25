# Arrays — Complete Interview Guide

## Concept

An **array** is a contiguous block of memory storing elements of the same type, accessible in O(1) time via index.

In Python, `list` is a dynamic array (resizable). For fixed-type arrays, use `array` module or `numpy`.

---

## Theory

### Memory Layout

```
Index:  0    1    2    3    4
Value: [10] [20] [30] [40] [50]
Addr:  100  104  108  112  116   (4 bytes each for int32)

address(i) = base_address + i × element_size
```

### Dynamic Array (Python list) Internals

Python lists over-allocate memory to achieve amortized O(1) appends. When capacity is exceeded, a new array ~2× larger is allocated and elements are copied.

```python
import sys
lst = []
for i in range(10):
    print(f"len={len(lst)}, size={sys.getsizeof(lst)} bytes")
    lst.append(i)
```

---

## Key Interview Points

- **Access is O(1)** — direct index calculation.
- **Insert/Delete at middle is O(n)** — requires shifting elements.
- **Append is O(1) amortized** — occasional O(n) resize.
- Python `list` is NOT a linked list — it's a dynamic array.
- Know the difference between `list.append()` (O(1)) and `list.insert(0, x)` (O(n)).
- Two-pointer and sliding window patterns are array-specific techniques.

---

## Complexity

| Operation | Average | Worst |
|---|---|---|
| Access by index | O(1) | O(1) |
| Search (unsorted) | O(n) | O(n) |
| Search (sorted, binary) | O(log n) | O(log n) |
| Insert at end | O(1) amortized | O(n) resize |
| Insert at index | O(n) | O(n) |
| Delete at end | O(1) | O(1) |
| Delete at index | O(n) | O(n) |
| Space | O(n) | O(n) |

---

## Common Mistakes

1. **Off-by-one errors** — `range(n)` vs `range(n+1)`, `arr[i]` vs `arr[i-1]`.
2. **Modifying list while iterating** — use a copy or iterate backwards.
3. **Forgetting Python slicing creates a copy** — `arr[:]` is O(n).
4. **Using `in` on a list** — O(n); use a set for O(1) lookup.
5. **Not handling empty array** — always check `if not arr`.
6. **Integer overflow** — Python handles big ints natively, but be aware in Java/C++.

---

## Algorithm Patterns

### Two Pointers

```python
def two_sum_sorted(arr, target):
    """Find pair summing to target in sorted array. O(n) time, O(1) space."""
    left, right = 0, len(arr) - 1
    while left < right:
        s = arr[left] + arr[right]
        if s == target:
            return [left, right]
        elif s < target:
            left += 1
        else:
            right -= 1
    return []

# Test
print(two_sum_sorted([1, 2, 3, 4, 6], 6))  # [1, 3]
```

### Sliding Window

```python
def max_sum_subarray(arr, k):
    """Maximum sum of subarray of size k. O(n) time, O(1) space."""
    if len(arr) < k:
        return -1
    window_sum = sum(arr[:k])
    max_sum = window_sum
    for i in range(k, len(arr)):
        window_sum += arr[i] - arr[i - k]
        max_sum = max(max_sum, window_sum)
    return max_sum

# Test
print(max_sum_subarray([2, 1, 5, 1, 3, 2], 3))  # 9
```

### Prefix Sum

```python
def range_sum_query(arr, queries):
    """Answer range sum queries in O(1) after O(n) preprocessing."""
    n = len(arr)
    prefix = [0] * (n + 1)
    for i in range(n):
        prefix[i + 1] = prefix[i] + arr[i]
    
    results = []
    for l, r in queries:  # inclusive [l, r]
        results.append(prefix[r + 1] - prefix[l])
    return results

# Test
arr = [1, 3, 5, 7, 9]
print(range_sum_query(arr, [(1, 3), (0, 4)]))  # [15, 25]
```

### Kadane's Algorithm (Maximum Subarray)

```python
def max_subarray(arr):
    """Maximum sum contiguous subarray. O(n) time, O(1) space."""
    max_sum = current_sum = arr[0]
    for num in arr[1:]:
        current_sum = max(num, current_sum + num)
        max_sum = max(max_sum, current_sum)
    return max_sum

# Test
print(max_subarray([-2, 1, -3, 4, -1, 2, 1, -5, 4]))  # 6
```

### Dutch National Flag (3-way partition)

```python
def sort_colors(arr):
    """Sort array of 0s, 1s, 2s in-place. O(n) time, O(1) space."""
    low = mid = 0
    high = len(arr) - 1
    while mid <= high:
        if arr[mid] == 0:
            arr[low], arr[mid] = arr[mid], arr[low]
            low += 1
            mid += 1
        elif arr[mid] == 1:
            mid += 1
        else:
            arr[mid], arr[high] = arr[high], arr[mid]
            high -= 1
    return arr

# Test
print(sort_colors([2, 0, 2, 1, 1, 0]))  # [0, 0, 1, 1, 2, 2]
```

---

## Variations

- **Subarray problems** → Kadane's, prefix sum
- **Pair/triplet problems** → Two pointers, hash map
- **Rotation problems** → Reverse technique
- **Matrix problems** → 2D array traversal, spiral order
- **Interval problems** → Sort by start, merge overlapping

---

## Practice Questions

### Easy
1. Find the maximum element in an array.
2. Reverse an array in-place.
3. Check if array is sorted.
4. Find second largest element.
5. Move all zeros to end (maintain relative order).
6. Remove duplicates from sorted array.

### Medium
7. **Two Sum** — find pair summing to target (LeetCode #1).
8. **Best Time to Buy and Sell Stock** — max profit (LeetCode #121).
9. **Maximum Subarray** — Kadane's algorithm (LeetCode #53).
10. **Product of Array Except Self** — no division (LeetCode #238).
11. **Container With Most Water** — two pointers (LeetCode #11).
12. **3Sum** — find all triplets summing to zero (LeetCode #15).
13. **Rotate Array** by k positions (LeetCode #189).
14. **Find Minimum in Rotated Sorted Array** (LeetCode #153).

### Hard
15. **Trapping Rain Water** — two pointers or stack (LeetCode #42).
16. **Sliding Window Maximum** — deque approach (LeetCode #239).
17. **Median of Two Sorted Arrays** — O(log(m+n)) (LeetCode #4).
18. **First Missing Positive** — O(n) time, O(1) space (LeetCode #41).
