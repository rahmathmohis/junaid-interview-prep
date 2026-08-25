# Strings — Complete Interview Guide

## Concept

A **string** is a sequence of characters. In Python, strings are **immutable** sequences of Unicode code points.

---

## Theory

### Python String Internals

```python
s = "hello"
# Immutable: s[0] = 'H' raises TypeError
# Each operation creates a new string

# String interning — Python caches short strings
a = "hello"
b = "hello"
print(a is b)   # True (interned)

c = "hello world"
d = "hello world"
print(c is d)   # May be False (not always interned)
```

### String Encoding

- **ASCII** — 128 characters, 1 byte each.
- **UTF-8** — Variable width (1-4 bytes), backward compatible with ASCII.
- **UTF-16** — 2 or 4 bytes per character.
- Python 3 strings are Unicode by default.

```python
s = "hello"
print(s.encode('utf-8'))    # b'hello'
print(s.encode('utf-16'))   # b'\xff\xfeh\x00e\x00l\x00l\x00o\x00'
```

---

## Key Interview Points

- Python strings are **immutable** — concatenation in a loop is O(n²); use `''.join(list)`.
- `ord('a')` = 97, `chr(97)` = 'a' — useful for character arithmetic.
- Know string methods: `split`, `join`, `strip`, `replace`, `find`, `count`, `startswith`, `endswith`.
- Anagram check: sort both strings or use `Counter`.
- Palindrome check: `s == s[::-1]` or two pointers.
- Sliding window is the go-to pattern for substring problems.

---

## Complexity

| Operation | Time | Notes |
|---|---|---|
| Access by index | O(1) | |
| Concatenation (`+`) | O(n) | Creates new string |
| `''.join(list)` | O(n) | Preferred for building strings |
| `in` operator | O(n·m) | Substring search |
| `find()` | O(n·m) | Naive; KMP is O(n+m) |
| `split()` | O(n) | |
| `replace()` | O(n) | |
| Slicing `s[i:j]` | O(j-i) | Creates new string |

---

## Common Mistakes

1. **String concatenation in loop** — use `list.append()` + `''.join()`.
2. **Forgetting case sensitivity** — use `.lower()` or `.upper()` to normalize.
3. **Not handling empty string** — always check `if not s`.
4. **Confusing `find()` and `index()`** — `find()` returns -1 on miss; `index()` raises ValueError.
5. **Assuming ASCII** — use `ord(c) - ord('a')` only for lowercase letters.

---

## Algorithm Patterns

### Anagram Check

```python
from collections import Counter

def is_anagram(s, t):
    """Check if t is an anagram of s. O(n) time, O(1) space (26 chars)."""
    if len(s) != len(t):
        return False
    return Counter(s) == Counter(t)

# Alternative: sort
def is_anagram_sort(s, t):
    return sorted(s) == sorted(t)  # O(n log n)

# Test
print(is_anagram("anagram", "nagaram"))  # True
print(is_anagram("rat", "car"))          # False
```

### Palindrome Check

```python
def is_palindrome(s):
    """Check palindrome ignoring non-alphanumeric. O(n) time, O(1) space."""
    left, right = 0, len(s) - 1
    while left < right:
        while left < right and not s[left].isalnum():
            left += 1
        while left < right and not s[right].isalnum():
            right -= 1
        if s[left].lower() != s[right].lower():
            return False
        left += 1
        right -= 1
    return True

# Test
print(is_palindrome("A man, a plan, a canal: Panama"))  # True
```

### Sliding Window — Longest Substring Without Repeating Characters

```python
def length_of_longest_substring(s):
    """O(n) time, O(min(n, alphabet)) space."""
    char_index = {}
    max_len = start = 0
    for end, char in enumerate(s):
        if char in char_index and char_index[char] >= start:
            start = char_index[char] + 1
        char_index[char] = end
        max_len = max(max_len, end - start + 1)
    return max_len

# Test
print(length_of_longest_substring("abcabcbb"))  # 3
print(length_of_longest_substring("pwwkew"))    # 3
```

### KMP Pattern Matching

```python
def kmp_search(text, pattern):
    """Find all occurrences of pattern in text. O(n+m) time."""
    def build_lps(pattern):
        """Longest Proper Prefix which is also Suffix."""
        lps = [0] * len(pattern)
        length = 0
        i = 1
        while i < len(pattern):
            if pattern[i] == pattern[length]:
                length += 1
                lps[i] = length
                i += 1
            elif length != 0:
                length = lps[length - 1]
            else:
                lps[i] = 0
                i += 1
        return lps
    
    n, m = len(text), len(pattern)
    lps = build_lps(pattern)
    results = []
    i = j = 0
    while i < n:
        if text[i] == pattern[j]:
            i += 1
            j += 1
        if j == m:
            results.append(i - j)
            j = lps[j - 1]
        elif i < n and text[i] != pattern[j]:
            if j != 0:
                j = lps[j - 1]
            else:
                i += 1
    return results

# Test
print(kmp_search("AABAACAADAABAABA", "AABA"))  # [0, 9, 12]
```

### String Compression

```python
def compress(s):
    """Run-length encoding. O(n) time, O(n) space."""
    if not s:
        return s
    result = []
    count = 1
    for i in range(1, len(s)):
        if s[i] == s[i-1]:
            count += 1
        else:
            result.append(s[i-1] + (str(count) if count > 1 else ''))
            count = 1
    result.append(s[-1] + (str(count) if count > 1 else ''))
    compressed = ''.join(result)
    return compressed if len(compressed) < len(s) else s

# Test
print(compress("aabcccccaaa"))  # "a2bc5a3"
print(compress("abcdef"))       # "abcdef" (no compression benefit)
```

---

## Variations

- **Substring problems** → Sliding window
- **Pattern matching** → KMP, Rabin-Karp, Z-algorithm
- **Anagram/permutation** → Character frequency map
- **Palindrome** → Two pointers, expand around center
- **String manipulation** → Stack (for balanced brackets, etc.)

---

## Practice Questions

### Easy
1. Reverse a string in-place.
2. Check if string is palindrome.
3. Count vowels in a string.
4. Check if two strings are anagrams.
5. Find first non-repeating character.
6. Count occurrences of a character.

### Medium
7. **Longest Substring Without Repeating Characters** (LeetCode #3).
8. **Longest Palindromic Substring** — expand around center (LeetCode #5).
9. **Group Anagrams** — hash map with sorted key (LeetCode #49).
10. **Valid Parentheses** — stack (LeetCode #20).
11. **Minimum Window Substring** — sliding window (LeetCode #76).
12. **String to Integer (atoi)** (LeetCode #8).
13. **Zigzag Conversion** (LeetCode #6).
14. **Decode Ways** — DP (LeetCode #91).

### Hard
15. **Regular Expression Matching** — DP (LeetCode #10).
16. **Wildcard Matching** — DP (LeetCode #44).
17. **Shortest Palindrome** — KMP (LeetCode #214).
18. **Concatenated Words** (LeetCode #472).
