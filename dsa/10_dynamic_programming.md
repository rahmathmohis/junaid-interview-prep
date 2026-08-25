# Dynamic Programming — Complete Interview Guide

## Concept

**Dynamic Programming (DP)** solves problems by breaking them into overlapping subproblems, solving each once, and storing results to avoid redundant computation.

**Two conditions for DP:**
1. **Optimal substructure** — optimal solution contains optimal solutions to subproblems.
2. **Overlapping subproblems** — same subproblems are solved multiple times.

---

## Theory

### Two Approaches

| Approach | Direction | Method | Space |
|---|---|---|---|
| **Top-down (Memoization)** | Problem → subproblems | Recursion + cache | O(n) cache |
| **Bottom-up (Tabulation)** | Subproblems → problem | Iterative table | O(n) or O(1) optimized |

```python
# Example: Fibonacci

# Naive recursion — O(2^n) time
def fib_naive(n):
    if n <= 1: return n
    return fib_naive(n-1) + fib_naive(n-2)

# Top-down memoization — O(n) time, O(n) space
from functools import lru_cache
@lru_cache(maxsize=None)
def fib_memo(n):
    if n <= 1: return n
    return fib_memo(n-1) + fib_memo(n-2)

# Bottom-up tabulation — O(n) time, O(n) space
def fib_tab(n):
    if n <= 1: return n
    dp = [0] * (n + 1)
    dp[1] = 1
    for i in range(2, n + 1):
        dp[i] = dp[i-1] + dp[i-2]
    return dp[n]

# Space-optimized — O(n) time, O(1) space
def fib_opt(n):
    if n <= 1: return n
    a, b = 0, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    return b
```

---

## Key Interview Points

- **Identify the state** — what parameters uniquely define a subproblem?
- **Define the recurrence** — how does dp[i] relate to smaller subproblems?
- **Base cases** — what are the smallest subproblems?
- **Transition** — fill the table in the right order.
- **Space optimization** — often can reduce O(n) to O(1) by keeping only last few values.
- Common patterns: 1D DP, 2D DP, interval DP, knapsack, LCS/LIS.

---

## Complexity

Varies by problem. Generally:
- Time: O(states × transition cost)
- Space: O(states), often reducible

---

## Common Mistakes

1. **Wrong base cases** — off-by-one in dp array initialization.
2. **Wrong recurrence** — not considering all transitions.
3. **Forgetting to handle edge cases** — empty string, n=0.
4. **Not optimizing space** when asked for O(1) space.
5. **Greedy when DP is needed** — greedy doesn't always give optimal.

---

## Classic Problems

### 1. 0/1 Knapsack

```python
def knapsack(weights, values, capacity):
    """
    0/1 Knapsack: maximize value with weight constraint.
    Each item can be taken at most once.
    O(n * capacity) time and space.
    """
    n = len(weights)
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]
    
    for i in range(1, n + 1):
        for w in range(capacity + 1):
            # Don't take item i
            dp[i][w] = dp[i-1][w]
            # Take item i (if it fits)
            if weights[i-1] <= w:
                dp[i][w] = max(dp[i][w], dp[i-1][w - weights[i-1]] + values[i-1])
    
    return dp[n][capacity]

# Space-optimized: O(capacity) space
def knapsack_opt(weights, values, capacity):
    dp = [0] * (capacity + 1)
    for i in range(len(weights)):
        for w in range(capacity, weights[i] - 1, -1):  # Reverse to avoid reuse
            dp[w] = max(dp[w], dp[w - weights[i]] + values[i])
    return dp[capacity]

# Test
weights = [1, 3, 4, 5]
values  = [1, 4, 5, 7]
print(knapsack_opt(weights, values, 7))  # 9
```

### 2. Longest Common Subsequence (LCS)

```python
def lcs(s1, s2):
    """
    LCS length. O(m*n) time and space.
    Subsequence: characters don't need to be contiguous.
    """
    m, n = len(s1), len(s2)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if s1[i-1] == s2[j-1]:
                dp[i][j] = dp[i-1][j-1] + 1
            else:
                dp[i][j] = max(dp[i-1][j], dp[i][j-1])
    
    return dp[m][n]

# Test
print(lcs("ABCBDAB", "BDCAB"))  # 4 (BCAB or BDAB)
```

### 3. Longest Increasing Subsequence (LIS)

```python
def lis(arr):
    """
    LIS length. O(n^2) DP or O(n log n) with patience sorting.
    """
    if not arr:
        return 0
    n = len(arr)
    dp = [1] * n  # Each element is LIS of length 1
    
    for i in range(1, n):
        for j in range(i):
            if arr[j] < arr[i]:
                dp[i] = max(dp[i], dp[j] + 1)
    
    return max(dp)

# O(n log n) version using binary search
import bisect
def lis_fast(arr):
    tails = []  # tails[i] = smallest tail of IS of length i+1
    for num in arr:
        pos = bisect.bisect_left(tails, num)
        if pos == len(tails):
            tails.append(num)
        else:
            tails[pos] = num
    return len(tails)

# Test
print(lis([10, 9, 2, 5, 3, 7, 101, 18]))  # 4 (2,3,7,101 or 2,5,7,101)
print(lis_fast([10, 9, 2, 5, 3, 7, 101, 18]))  # 4
```

### 4. Coin Change

```python
def coin_change(coins, amount):
    """
    Minimum coins to make amount. O(amount * len(coins)) time.
    Returns -1 if impossible.
    """
    dp = [float('inf')] * (amount + 1)
    dp[0] = 0
    
    for coin in coins:
        for x in range(coin, amount + 1):
            dp[x] = min(dp[x], dp[x - coin] + 1)
    
    return dp[amount] if dp[amount] != float('inf') else -1

# Test
print(coin_change([1, 5, 11], 15))  # 3 (5+5+5)
print(coin_change([2], 3))          # -1
```

### 5. Edit Distance (Levenshtein)

```python
def edit_distance(word1, word2):
    """
    Minimum operations (insert, delete, replace) to convert word1 to word2.
    O(m*n) time and space.
    """
    m, n = len(word1), len(word2)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    
    # Base cases
    for i in range(m + 1): dp[i][0] = i  # Delete all chars
    for j in range(n + 1): dp[0][j] = j  # Insert all chars
    
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if word1[i-1] == word2[j-1]:
                dp[i][j] = dp[i-1][j-1]  # No operation needed
            else:
                dp[i][j] = 1 + min(
                    dp[i-1][j],    # Delete from word1
                    dp[i][j-1],    # Insert into word1
                    dp[i-1][j-1]   # Replace
                )
    
    return dp[m][n]

# Test
print(edit_distance("horse", "ros"))  # 3
print(edit_distance("intention", "execution"))  # 5
```

### 6. House Robber

```python
def rob(nums):
    """
    Max money without robbing adjacent houses. O(n) time, O(1) space.
    """
    if not nums: return 0
    if len(nums) == 1: return nums[0]
    
    prev2, prev1 = 0, 0
    for num in nums:
        curr = max(prev1, prev2 + num)
        prev2, prev1 = prev1, curr
    return prev1

# Test
print(rob([2, 7, 9, 3, 1]))  # 12 (2+9+1)
print(rob([1, 2, 3, 1]))     # 4 (1+3)
```

### 7. Unique Paths

```python
def unique_paths(m, n):
    """
    Count paths from top-left to bottom-right (only right/down moves).
    O(m*n) time, O(n) space.
    """
    dp = [1] * n
    for _ in range(1, m):
        for j in range(1, n):
            dp[j] += dp[j-1]
    return dp[n-1]

# Test
print(unique_paths(3, 7))  # 28
```

---

## DP Patterns Summary

| Pattern | Example Problems |
|---|---|
| Linear DP | Fibonacci, House Robber, Climbing Stairs |
| Knapsack | 0/1 Knapsack, Coin Change, Partition Equal Subset Sum |
| LCS/LIS | LCS, LIS, Edit Distance |
| Interval DP | Matrix Chain Multiplication, Burst Balloons |
| Tree DP | House Robber III, Diameter of Tree |
| State machine | Best Time to Buy/Sell Stock with cooldown |
| Digit DP | Count numbers with specific digit properties |

---

## Practice Questions

### Easy
1. Climbing Stairs (LeetCode #70).
2. House Robber (LeetCode #198).
3. Maximum Subarray — Kadane's (LeetCode #53).
4. Min Cost Climbing Stairs (LeetCode #746).

### Medium
5. **Coin Change** (LeetCode #322).
6. **Longest Increasing Subsequence** (LeetCode #300).
7. **Unique Paths** (LeetCode #62).
8. **Jump Game** (LeetCode #55).
9. **Word Break** (LeetCode #139).
10. **Partition Equal Subset Sum** (LeetCode #416).
11. **Longest Common Subsequence** (LeetCode #1143).
12. **Decode Ways** (LeetCode #91).

### Hard
13. **Edit Distance** (LeetCode #72).
14. **Burst Balloons** (LeetCode #312).
15. **Regular Expression Matching** (LeetCode #10).
16. **Distinct Subsequences** (LeetCode #115).
17. **Best Time to Buy and Sell Stock IV** (LeetCode #188).
