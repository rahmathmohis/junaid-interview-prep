# Sorting Algorithms — Complete Interview Guide

## Concept

**Sorting** arranges elements in a defined order (ascending/descending). Choosing the right algorithm depends on data size, memory constraints, stability requirements, and whether data is nearly sorted.

---

## Complexity Comparison

| Algorithm | Best | Average | Worst | Space | Stable? | Notes |
|---|---|---|---|---|---|---|
| Bubble Sort | O(n) | O(n²) | O(n²) | O(1) | ✅ | Educational only |
| Selection Sort | O(n²) | O(n²) | O(n²) | O(1) | ❌ | Minimizes swaps |
| Insertion Sort | O(n) | O(n²) | O(n²) | O(1) | ✅ | Best for nearly sorted |
| Merge Sort | O(n log n) | O(n log n) | O(n log n) | O(n) | ✅ | Guaranteed O(n log n) |
| Quick Sort | O(n log n) | O(n log n) | O(n²) | O(log n) | ❌ | Fastest in practice |
| Heap Sort | O(n log n) | O(n log n) | O(n log n) | O(1) | ❌ | In-place, not cache-friendly |
| Counting Sort | O(n+k) | O(n+k) | O(n+k) | O(k) | ✅ | Only for integers in range |
| Radix Sort | O(nk) | O(nk) | O(nk) | O(n+k) | ✅ | For integers/strings |
| Tim Sort | O(n) | O(n log n) | O(n log n) | O(n) | ✅ | Python's built-in sort |

---

## Key Interview Points

- **Python's `sort()` uses Timsort** — hybrid of merge sort and insertion sort.
- **Stable sort** preserves relative order of equal elements.
- **Quick sort** is fastest in practice due to cache efficiency, despite O(n²) worst case.
- **Merge sort** is preferred when stability is required or for linked lists.
- **Counting/Radix sort** beats O(n log n) for integers in a known range.
- Know when to use each algorithm.

---

## Implementations

### Merge Sort

```python
def merge_sort(arr):
    """
    Divide and conquer. O(n log n) time, O(n) space.
    Stable sort. Best for linked lists and external sorting.
    """
    if len(arr) <= 1:
        return arr
    
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    return merge(left, right)

def merge(left, right):
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:  # <= for stability
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result

# Test
print(merge_sort([38, 27, 43, 3, 9, 82, 10]))
# [3, 9, 10, 27, 38, 43, 82]
```

### Quick Sort

```python
def quick_sort(arr, low=0, high=None):
    """
    Divide and conquer. O(n log n) avg, O(n²) worst.
    O(log n) space (call stack). Not stable.
    """
    if high is None:
        high = len(arr) - 1
    if low < high:
        pivot_idx = partition(arr, low, high)
        quick_sort(arr, low, pivot_idx - 1)
        quick_sort(arr, pivot_idx + 1, high)
    return arr

def partition(arr, low, high):
    """Lomuto partition scheme."""
    pivot = arr[high]
    i = low - 1
    for j in range(low, high):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]
    arr[i+1], arr[high] = arr[high], arr[i+1]
    return i + 1

# Randomized quick sort (avoids O(n²) worst case)
import random
def quick_sort_random(arr, low=0, high=None):
    if high is None:
        high = len(arr) - 1
    if low < high:
        # Random pivot selection
        rand_idx = random.randint(low, high)
        arr[rand_idx], arr[high] = arr[high], arr[rand_idx]
        pivot_idx = partition(arr, low, high)
        quick_sort_random(arr, low, pivot_idx - 1)
        quick_sort_random(arr, pivot_idx + 1, high)
    return arr

# Test
print(quick_sort([10, 7, 8, 9, 1, 5]))
# [1, 5, 7, 8, 9, 10]
```

### Heap Sort

```python
def heap_sort(arr):
    """
    O(n log n) time, O(1) space. Not stable.
    Uses max-heap.
    """
    n = len(arr)
    
    # Build max-heap
    for i in range(n // 2 - 1, -1, -1):
        heapify(arr, n, i)
    
    # Extract elements one by one
    for i in range(n - 1, 0, -1):
        arr[0], arr[i] = arr[i], arr[0]  # Move max to end
        heapify(arr, i, 0)
    
    return arr

def heapify(arr, n, i):
    """Maintain max-heap property."""
    largest = i
    left = 2 * i + 1
    right = 2 * i + 2
    
    if left < n and arr[left] > arr[largest]:
        largest = left
    if right < n and arr[right] > arr[largest]:
        largest = right
    
    if largest != i:
        arr[i], arr[largest] = arr[largest], arr[i]
        heapify(arr, n, largest)

# Test
print(heap_sort([12, 11, 13, 5, 6, 7]))
# [5, 6, 7, 11, 12, 13]
```

### Counting Sort

```python
def counting_sort(arr, max_val=None):
    """
    O(n + k) time and space where k = range of values.
    Only for non-negative integers. Stable.
    """
    if not arr:
        return arr
    if max_val is None:
        max_val = max(arr)
    
    count = [0] * (max_val + 1)
    for num in arr:
        count[num] += 1
    
    # Cumulative count for stability
    for i in range(1, len(count)):
        count[i] += count[i-1]
    
    output = [0] * len(arr)
    for num in reversed(arr):  # Reverse for stability
        output[count[num] - 1] = num
        count[num] -= 1
    
    return output

# Test
print(counting_sort([4, 2, 2, 8, 3, 3, 1]))
# [1, 2, 2, 3, 3, 4, 8]
```

### Insertion Sort (best for nearly sorted)

```python
def insertion_sort(arr):
    """
    O(n) best case (sorted), O(n²) worst.
    O(1) space. Stable. Best for small/nearly sorted arrays.
    """
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
    return arr

# Test
print(insertion_sort([12, 11, 13, 5, 6]))
# [5, 6, 11, 12, 13]
```

---

## Python Built-in Sorting

```python
# list.sort() — in-place, Timsort, O(n log n)
arr = [3, 1, 4, 1, 5, 9]
arr.sort()                          # Ascending
arr.sort(reverse=True)              # Descending
arr.sort(key=lambda x: -x)         # Custom key

# sorted() — returns new list
result = sorted(arr)
result = sorted(arr, key=len)       # Sort strings by length
result = sorted(arr, key=lambda x: (x[1], x[0]))  # Multi-key sort

# Sort objects
students = [('Alice', 90), ('Bob', 85), ('Charlie', 90)]
students.sort(key=lambda s: (-s[1], s[0]))  # By grade desc, name asc
```

---

## Common Interview Questions

### Q: Why is Quick Sort faster than Merge Sort in practice?

**Answer:** Quick Sort has better **cache performance** because it sorts in-place (better locality of reference). Merge Sort requires O(n) extra space and has more memory allocations. However, Merge Sort guarantees O(n log n) while Quick Sort degrades to O(n²) on sorted/reverse-sorted input without randomization.

### Q: When would you use Merge Sort over Quick Sort?

**Answer:**
- When **stability** is required.
- When sorting **linked lists** (merge sort doesn't need random access).
- When **worst-case guarantee** is needed (e.g., real-time systems).
- For **external sorting** (data doesn't fit in memory).

---

## Practice Questions

### Easy
1. Sort an array of 0s, 1s, and 2s (Dutch National Flag).
2. Find the kth largest element.
3. Check if array is sorted.

### Medium
4. **Sort Colors** (LeetCode #75).
5. **Kth Largest Element in Array** — quickselect (LeetCode #215).
6. **Merge Intervals** (LeetCode #56).
7. **Sort List** — merge sort on linked list (LeetCode #148).
8. **Meeting Rooms II** — sort + heap (LeetCode #253).

### Hard
9. **Count of Smaller Numbers After Self** (LeetCode #315).
10. **Reverse Pairs** (LeetCode #493).
