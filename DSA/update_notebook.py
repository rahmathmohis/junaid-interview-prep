import json

# Read the notebook
with open(r"C:\Users\rahma\Downloads\Interview-prep\junaid-interview-prep\DSA\Top_50_Coding_Questions.ipynb", 'r', encoding='utf-8') as f:
    notebook = json.load(f)

# Define additions for each problem cell index
# Each entry: cell_index -> (takeaway, interviewer_expects_list, follow_up_list, common_mistakes_list, edge_cases_list)
additions = {
    2: {
        "takeaway": "**🔑 Key Takeaway:** The mathematical approach (modulo + integer division) reverses digits in O(1) space, while the string approach is simpler but uses O(n) space. Both are O(n) time where n = number of digits.",
        "interviewer_expects": [
            "Know both the string-based and mathematical (modulo) approaches",
            "Correctly handle negative numbers by preserving the sign",
            "Handle trailing zeros that become leading zeros after reversal (e.g., 100 → 1)"
        ],
        "follow_up": [
            "How would you check if a number is a palindrome without converting to string?",
            "What happens if the reversed number overflows a 32-bit integer? (LeetCode 7 variant)",
            "Can you reverse only the digits between two given positions in a number?"
        ],
        "common_mistakes": [
            "Forgetting to handle negative numbers — the sign must be preserved separately",
            "Not handling numbers ending in 0 (e.g., 100 reverses to 1, not 001)",
            "Using string slicing [::-1] without considering the sign character"
        ],
        "edge_cases": [
            "n = 0 → should return 0",
            "Negative numbers like -12345 → should return -54321",
            "Numbers with trailing zeros like 100 → should return 1 (not 001)"
        ]
    },
    4: {
        "takeaway": "**🔑 Key Takeaway:** Recursive Fibonacci is O(2^n) due to repeated subproblems. The iterative approach reduces this to O(n) time and O(1) working space. Memoization bridges the gap at O(n) time and O(n) space.",
        "interviewer_expects": [
            "Explain why naive recursion is exponential and how memoization/DP fixes it",
            "Implement the iterative O(n) solution using just two variables",
            "Know that matrix exponentiation can solve Fibonacci in O(log n) time"
        ],
        "follow_up": [
            "How would you find the Nth Fibonacci number (not the series) in O(log n) time?",
            "What is the space complexity if you only need the Nth term, not the full series?",
            "How does memoization differ from tabulation (bottom-up DP) for Fibonacci?"
        ],
        "common_mistakes": [
            "Confusing 0-indexed vs 1-indexed Fibonacci (F(0)=0, F(1)=1 vs F(1)=1, F(2)=1)",
            "Forgetting base cases in recursion, causing infinite recursion or wrong results",
            "Using the recursive approach for large n without memoization, causing TLE"
        ],
        "edge_cases": [
            "n = 0 → should return empty list []",
            "n = 1 → should return [0]",
            "n = 2 → should return [0, 1] (not [1, 1])"
        ]
    },
    6: {
        "takeaway": "**🔑 Key Takeaway:** The Euclidean algorithm computes GCD in O(log(min(a,b))) time by repeatedly replacing (a, b) with (b, a%b) until b=0. LCM can be derived as (a*b) / GCD(a,b).",
        "interviewer_expects": [
            "Implement the Euclidean algorithm iteratively and explain why it terminates",
            "Derive LCM from GCD: LCM(a,b) = (a * b) // GCD(a,b)",
            "Handle edge cases: GCD(0, n) = n, GCD(negative, positive) using abs()"
        ],
        "follow_up": [
            "How would you compute GCD of an array of numbers?",
            "What is the relationship between GCD and LCM? Prove that GCD(a,b) * LCM(a,b) = a*b",
            "How does the Extended Euclidean Algorithm work and when is it used?"
        ],
        "common_mistakes": [
            "Not handling the case where one or both inputs are 0 (GCD(0,n) = n)",
            "Integer overflow when computing a*b for LCM with large numbers — divide first",
            "Forgetting that GCD is always positive, so inputs should be treated as absolute values"
        ],
        "edge_cases": [
            "GCD(0, 5) = 5 and GCD(0, 0) is undefined (or 0 by convention)",
            "GCD of negative numbers: GCD(-12, 8) = GCD(12, 8) = 4",
            "GCD(1, n) = 1 for any n (1 divides everything)"
        ]
    },
    8: {
        "takeaway": "**🔑 Key Takeaway:** A perfect number equals the sum of its proper divisors. Checking divisors up to √n reduces time from O(n) to O(√n). Known perfect numbers: 6, 28, 496, 8128.",
        "interviewer_expects": [
            "Optimize from O(n) to O(√n) by checking divisors in pairs up to the square root",
            "Correctly exclude n itself from the divisor sum (only proper divisors)",
            "Know that all known perfect numbers are even; no odd perfect number has been found"
        ],
        "follow_up": [
            "What is the connection between perfect numbers and Mersenne primes?",
            "How would you find all perfect numbers up to N efficiently?",
            "What are abundant numbers and deficient numbers? How do they relate to perfect numbers?"
        ],
        "common_mistakes": [
            "Including n itself in the divisor sum (should only sum proper divisors, i.e., divisors < n)",
            "Off-by-one error at the square root: when i*i == n, only add i once, not twice",
            "Returning True for n=1 (divisor sum of 1 is 0, not 1, so 1 is not perfect)"
        ],
        "edge_cases": [
            "n = 1 → False (sum of proper divisors is 0)",
            "n = 6 → True (1+2+3 = 6)",
            "n = 28 → True (1+2+4+7+14 = 28)"
        ]
    },
    10: {
        "takeaway": "**🔑 Key Takeaway:** Two strings are anagrams if they have the same character frequencies. Using a hash map (Counter) gives O(n) time vs O(n log n) for sorting. Both approaches use O(1) space for fixed alphabet (26 letters).",
        "interviewer_expects": [
            "Use Counter/frequency map for O(n) solution instead of sorting",
            "Handle case sensitivity and spaces (clarify with interviewer whether to ignore them)",
            "Know that strings of different lengths can never be anagrams"
        ],
        "follow_up": [
            "How would you check if one string is a rotation of another?",
            "Given a list of strings, group all anagrams together (LeetCode 49)?",
            "How would you find all anagram substrings of pattern p in string s (LeetCode 438)?"
        ],
        "common_mistakes": [
            "Not checking length equality first — different length strings cannot be anagrams",
            "Forgetting to handle case sensitivity (e.g., 'Listen' vs 'Silent' — should normalize case)",
            "Counting spaces or punctuation when the problem expects only alphabetic characters"
        ],
        "edge_cases": [
            "Empty strings: two empty strings are anagrams of each other",
            "Single character strings: 'a' and 'a' are anagrams, 'a' and 'b' are not",
            "Strings with spaces or special characters — clarify if they should be ignored"
        ]
    },
    12: {
        "takeaway": "**🔑 Key Takeaway:** A palindrome reads the same forwards and backwards. The two-pointer approach checks characters from both ends in O(n) time and O(1) space, avoiding the O(n) space of string reversal.",
        "interviewer_expects": [
            "Implement the two-pointer approach for O(1) space complexity",
            "Handle case insensitivity and non-alphanumeric characters for real-world inputs",
            "Know the difference between palindrome string check and palindrome number check"
        ],
        "follow_up": [
            "How would you check if a linked list is a palindrome in O(n) time and O(1) space?",
            "What is the minimum number of characters to insert to make a string a palindrome?",
            "How does the palindrome check relate to the Longest Palindromic Substring problem?"
        ],
        "common_mistakes": [
            "Using s == s[::-1] which creates a new string (O(n) space) — mention the two-pointer alternative",
            "Not handling case sensitivity: 'Racecar' should be considered a palindrome",
            "Not handling non-alphanumeric characters for problems like LeetCode 125 (Valid Palindrome)"
        ],
        "edge_cases": [
            "Empty string '' → True (vacuously palindrome)",
            "Single character 'a' → True",
            "String with spaces: 'race car' — depends on whether spaces are ignored"
        ]
    },
    14: {
        "takeaway": "**🔑 Key Takeaway:** Character frequency counting with a hash map runs in O(n) time and O(k) space where k is the alphabet size (at most 26 for lowercase letters, 128 for ASCII). This is a fundamental building block for many string problems.",
        "interviewer_expects": [
            "Use a dictionary or Counter for O(n) frequency counting",
            "Know that for fixed alphabet (26 letters), space is effectively O(1)",
            "Be able to sort characters by frequency for problems like 'sort characters by frequency'"
        ],
        "follow_up": [
            "How would you find the most frequent character in a string?",
            "How would you sort a string by character frequency (LeetCode 451)?",
            "How does character frequency counting help in the sliding window technique?"
        ],
        "common_mistakes": [
            "Using a nested loop O(n²) to count frequencies instead of a single-pass hash map",
            "Not handling case sensitivity — 'A' and 'a' may or may not be the same depending on the problem",
            "Forgetting that dict.get(char, 0) + 1 is needed to avoid KeyError when key doesn't exist"
        ],
        "edge_cases": [
            "Empty string → empty frequency map",
            "String with all identical characters: 'aaaa' → {'a': 4}",
            "String with Unicode or special characters — ensure the hash map handles them"
        ]
    },
    16: {
        "takeaway": "**🔑 Key Takeaway:** Wildcard matching with '?' (any single char) and '*' (any sequence) is solved optimally with DP in O(n*m) time and space. The key insight: '*' can match empty string or any sequence, so dp[i][j] depends on dp[i-1][j] and dp[i][j-1].",
        "interviewer_expects": [
            "Build the DP table correctly, especially handling '*' which matches zero or more characters",
            "Optimize space from O(n*m) to O(n) using a 1D DP array",
            "Distinguish between '?' (exactly one char) and '*' (zero or more chars)"
        ],
        "follow_up": [
            "How does wildcard matching differ from regular expression matching (LeetCode 10)?",
            "Can you solve wildcard matching using a greedy approach with two pointers?",
            "How would you handle multiple '*' characters in the pattern?"
        ],
        "common_mistakes": [
            "Confusing '?' with '*': '?' matches exactly one character, '*' matches zero or more",
            "Not initializing the DP base case: dp[0][j] = True only if all pattern chars up to j are '*'",
            "Off-by-one errors in the DP table when using 1-indexed vs 0-indexed strings"
        ],
        "edge_cases": [
            "Pattern is '*' → matches any string including empty string",
            "Pattern is '?' → matches any single character but not empty string",
            "Both string and pattern are empty → True"
        ]
    },
    18: {
        "takeaway": "**🔑 Key Takeaway:** Bubble Sort repeatedly swaps adjacent elements if they're in the wrong order. It's O(n²) worst/average case but O(n) best case (already sorted) with the early-exit optimization. It's stable and in-place.",
        "interviewer_expects": [
            "Implement the optimized version with a 'swapped' flag for O(n) best case on sorted arrays",
            "Know that Bubble Sort is stable (equal elements maintain relative order)",
            "Explain why it's rarely used in practice compared to QuickSort or MergeSort"
        ],
        "follow_up": [
            "What makes a sorting algorithm stable, and why does it matter?",
            "How does Bubble Sort compare to Insertion Sort in terms of performance?",
            "After k passes of Bubble Sort, what can you guarantee about the array?"
        ],
        "common_mistakes": [
            "Not using the 'swapped' flag optimization, missing the O(n) best case for sorted arrays",
            "Wrong loop bounds: inner loop should go to n-i-1 to avoid re-checking sorted elements",
            "Confusing Bubble Sort with Selection Sort — they both do O(n²) comparisons but differ in swaps"
        ],
        "edge_cases": [
            "Already sorted array → O(n) with the swapped flag optimization",
            "Reverse sorted array → O(n²) worst case",
            "Array with all identical elements → O(n) with swapped flag (no swaps needed)"
        ]
    },
    20: {
        "takeaway": "**🔑 Key Takeaway:** Merge Sort is a divide-and-conquer algorithm with guaranteed O(n log n) time complexity in all cases. It's stable but requires O(n) extra space. It's the preferred algorithm for sorting linked lists.",
        "interviewer_expects": [
            "Implement the divide (split) and conquer (merge) steps correctly",
            "Know that Merge Sort is stable and guarantees O(n log n) unlike QuickSort",
            "Explain the O(n) space overhead and when it matters (e.g., memory-constrained systems)"
        ],
        "follow_up": [
            "How would you implement Merge Sort for a linked list (no random access)?",
            "What is the difference between top-down (recursive) and bottom-up (iterative) Merge Sort?",
            "How does Merge Sort relate to the Count Inversions problem?"
        ],
        "common_mistakes": [
            "Forgetting to handle the base case: arrays of length 0 or 1 are already sorted",
            "Incorrect merge step: not handling the remaining elements after one subarray is exhausted",
            "Modifying the original array during merge without using a temporary array"
        ],
        "edge_cases": [
            "Empty array [] → return []",
            "Single element [5] → return [5]",
            "Array with duplicate elements → stable sort preserves their relative order"
        ]
    },
    22: {
        "takeaway": "**🔑 Key Takeaway:** A leap year is divisible by 4, EXCEPT centuries (divisible by 100) which must also be divisible by 400. The order of conditions matters: check divisibility by 400 before 100 before 4.",
        "interviewer_expects": [
            "Apply the three-condition rule correctly: div by 400 OR (div by 4 AND NOT div by 100)",
            "Know the historical reason: the Gregorian calendar correction for the solar year",
            "Write it as a single boolean expression without nested if-else chains"
        ],
        "follow_up": [
            "How many leap years are there between year 1 and year N?",
            "How would you calculate the number of days between two dates?",
            "Why was the year 1900 not a leap year but 2000 was?"
        ],
        "common_mistakes": [
            "Checking only divisibility by 4 without the century exception (1900 would incorrectly be a leap year)",
            "Wrong order of conditions: must check 400 before 100, otherwise 400-divisible years are excluded",
            "Not handling year 0 or negative years (BCE years) if the problem requires historical accuracy"
        ],
        "edge_cases": [
            "Year 1900 → False (divisible by 100 but not 400)",
            "Year 2000 → True (divisible by 400)",
            "Year 2024 → True (divisible by 4, not by 100)"
        ]
    },
    24: {
        "takeaway": "**🔑 Key Takeaway:** Finding non-repeating characters requires two passes: first build a frequency map in O(n), then filter characters with frequency 1 in O(n). Total: O(n) time and O(k) space where k <= 26 for lowercase letters.",
        "interviewer_expects": [
            "Use a hash map for O(n) solution instead of O(n²) nested loops",
            "Know the variant: find the FIRST non-repeating character (LeetCode 387)",
            "Preserve the original order of characters in the output"
        ],
        "follow_up": [
            "How would you find the first non-repeating character in a stream of characters?",
            "How would you solve this using a single pass with an ordered dictionary?",
            "What data structure would you use to find the first unique character in O(1) per query?"
        ],
        "common_mistakes": [
            "Using O(n²) nested loops to check each character against all others",
            "Not preserving the original order when outputting non-repeating characters",
            "Confusing 'non-repeating' (appears exactly once) with 'unique' in different problem contexts"
        ],
        "edge_cases": [
            "All characters repeat → return empty string/list",
            "All characters are unique → return the entire string",
            "Single character string → that character is non-repeating"
        ]
    },
    26: {
        "takeaway": "**🔑 Key Takeaway:** Python's str.replace() handles substring replacement in O(n*m) time. For multiple replacements, use a single pass with a string builder. The built-in method is optimized and preferred unless the problem forbids it.",
        "interviewer_expects": [
            "Know Python's built-in str.replace() and its time complexity",
            "Implement a manual version using string splitting and joining",
            "Handle overlapping occurrences and case sensitivity"
        ],
        "follow_up": [
            "How would you replace all occurrences of multiple different substrings simultaneously?",
            "How does the KMP algorithm improve substring search from O(n*m) to O(n+m)?",
            "How would you implement a regex-based replacement?"
        ],
        "common_mistakes": [
            "Not handling the case where the old substring doesn't exist in the string",
            "Forgetting that str.replace() replaces ALL occurrences by default (use count parameter to limit)",
            "Creating O(n) intermediate strings in a loop instead of using join() for efficiency"
        ],
        "edge_cases": [
            "Old substring not found → return original string unchanged",
            "Old substring is empty → behavior depends on language/implementation",
            "Replacement string contains the old substring → avoid infinite loops in manual implementations"
        ]
    },
    28: {
        "takeaway": "**🔑 Key Takeaway:** Heap Sort uses a max-heap to sort in O(n log n) time and O(1) space (in-place). Building the heap takes O(n) using heapify from the bottom up. It's not stable but has guaranteed O(n log n) unlike QuickSort.",
        "interviewer_expects": [
            "Implement heapify (sift-down) correctly and build the heap bottom-up in O(n)",
            "Know that Heap Sort is in-place (O(1) space) unlike Merge Sort",
            "Explain why building a heap bottom-up is O(n) and not O(n log n)"
        ],
        "follow_up": [
            "Why is Heap Sort not commonly used in practice despite its O(n log n) guarantee?",
            "How would you use a heap to find the K largest elements in an array?",
            "What is the difference between a min-heap and max-heap, and when do you use each?"
        ],
        "common_mistakes": [
            "Building the heap top-down (O(n log n)) instead of bottom-up (O(n)) using heapify",
            "Wrong heapify direction: use sift-down (not sift-up) when building the heap",
            "Off-by-one in heap indices: for 0-indexed array, children of i are at 2i+1 and 2i+2"
        ],
        "edge_cases": [
            "Empty array → return as-is",
            "Array with one element → already sorted",
            "Array with all identical elements → heap operations still work correctly"
        ]
    },
    30: {
        "takeaway": "**🔑 Key Takeaway:** Replacing elements by their rank requires sorting a copy of the array and mapping each value to its rank using a hash map. This achieves O(n log n) time for sorting and O(n) for the mapping pass.",
        "interviewer_expects": [
            "Sort a copy (not the original) to preserve original positions",
            "Use a hash map to store rank assignments for O(1) lookup",
            "Handle duplicate values — they should get the same rank (dense ranking)"
        ],
        "follow_up": [
            "How would you implement fractional ranking (average rank for ties)?",
            "How does this problem relate to coordinate compression in competitive programming?",
            "How would you rank elements in descending order instead of ascending?"
        ],
        "common_mistakes": [
            "Sorting the original array instead of a copy, losing the original positions",
            "Assigning different ranks to duplicate values instead of the same rank",
            "Using 0-based ranks when the problem expects 1-based ranks"
        ],
        "edge_cases": [
            "Array with all identical elements → all get rank 1",
            "Already sorted array → ranks equal the positions (1, 2, 3, ...)",
            "Array with negative numbers → ranking still works, just sort normally"
        ]
    },
    32: {
        "takeaway": "**🔑 Key Takeaway:** The reversal algorithm rotates an array in O(n) time and O(1) space: reverse the first k elements, reverse the remaining n-k elements, then reverse the entire array. This avoids the O(n*k) brute force approach.",
        "interviewer_expects": [
            "Implement the three-reversal trick for O(n) time and O(1) space",
            "Handle k > n by using k = k % n to avoid unnecessary full rotations",
            "Distinguish between left rotation and right rotation"
        ],
        "follow_up": [
            "How would you rotate a matrix 90 degrees clockwise?",
            "How does the cyclic replacement approach work for array rotation?",
            "Given a rotated sorted array, how would you find a target element (LeetCode 33)?"
        ],
        "common_mistakes": [
            "Not normalizing k with k % n, causing index out of bounds for k >= n",
            "Confusing left rotation with right rotation — clarify direction with the interviewer",
            "Using O(n*k) brute force (shifting one position k times) instead of the reversal trick"
        ],
        "edge_cases": [
            "k = 0 → no rotation needed",
            "k = n → array returns to original state",
            "k > n → equivalent to k % n rotation"
        ]
    },
    34: {
        "takeaway": "**🔑 Key Takeaway:** Finding non-repeating elements in an array uses a hash map for O(n) time. For the special case of finding the one non-repeating element when all others appear twice, XOR gives O(n) time and O(1) space.",
        "interviewer_expects": [
            "Use a Counter/hash map for the general case in O(n) time",
            "Know the XOR trick for the special case: a XOR a = 0, so XOR of all elements leaves the unique one",
            "Handle the variant: find two non-repeating elements when all others appear twice"
        ],
        "follow_up": [
            "How would you find the single non-repeating element when all others appear three times?",
            "How would you find two non-repeating elements using XOR and bit manipulation?",
            "What if elements can appear any number of times — how do you find all unique elements?"
        ],
        "common_mistakes": [
            "Using O(n²) nested loops to check each element against all others",
            "Applying the XOR trick when elements appear more than twice (XOR only works for pairs)",
            "Not preserving the original order when outputting non-repeating elements"
        ],
        "edge_cases": [
            "All elements repeat → return empty list",
            "All elements are unique → return the entire array",
            "Array with one element → that element is non-repeating"
        ]
    },
    36: {
        "takeaway": "**🔑 Key Takeaway:** The expand-around-center approach finds the longest palindromic substring in O(n²) time and O(1) space. Manacher's algorithm achieves O(n) but is complex. For interviews, the expand-around-center approach is usually sufficient.",
        "interviewer_expects": [
            "Implement expand-around-center for both odd and even length palindromes",
            "Know the DP approach: dp[i][j] = True if s[i..j] is a palindrome",
            "Mention Manacher's algorithm as the O(n) optimal solution"
        ],
        "follow_up": [
            "How does Manacher's algorithm achieve O(n) time complexity?",
            "How would you count the total number of palindromic substrings (LeetCode 647)?",
            "What is the difference between longest palindromic substring and longest palindromic subsequence?"
        ],
        "common_mistakes": [
            "Only checking odd-length palindromes and missing even-length ones (like 'abba')",
            "Using O(n³) brute force (check all substrings) when O(n²) expand-around-center is expected",
            "Off-by-one errors when expanding: the center for even palindromes is between two characters"
        ],
        "edge_cases": [
            "Single character string → the character itself is the longest palindrome",
            "All identical characters 'aaaa' → the entire string is a palindrome",
            "No palindrome longer than 1 character → return any single character"
        ]
    },
    38: {
        "takeaway": "**🔑 Key Takeaway:** Factorial can be computed iteratively in O(n) time and O(1) space, or recursively in O(n) time and O(n) stack space. For large n, Python handles big integers natively, but other languages may overflow.",
        "interviewer_expects": [
            "Implement both iterative and recursive versions and compare their space complexity",
            "Know that factorial grows extremely fast: 20! is approximately 2.4 x 10^18 (overflows 64-bit int)",
            "Understand tail recursion optimization and why Python doesn't support it natively"
        ],
        "follow_up": [
            "How many trailing zeros does n! have? (Count factors of 5)",
            "How would you compute n! modulo a prime p efficiently?",
            "What is the time complexity of multiplying two large factorials?"
        ],
        "common_mistakes": [
            "Not handling the base case: 0! = 1 (not 0)",
            "Integer overflow for large n in languages with fixed-size integers (use long/BigInteger)",
            "Deep recursion causing stack overflow for large n — prefer iterative for large inputs"
        ],
        "edge_cases": [
            "n = 0 → 0! = 1 (by definition)",
            "n = 1 → 1! = 1",
            "Negative n → undefined (should raise an error or return -1)"
        ]
    },
    40: {
        "takeaway": "**🔑 Key Takeaway:** An Armstrong (narcissistic) number equals the sum of its digits each raised to the power of the number of digits. For 3-digit numbers: abc is Armstrong if a^3+b^3+c^3 = abc. Check: 153 = 1^3+5^3+3^3 = 1+125+27 = 153.",
        "interviewer_expects": [
            "Correctly compute the number of digits (d) and raise each digit to the power d",
            "Know examples: 1, 153, 370, 371, 407 are 3-digit Armstrong numbers",
            "Implement efficiently without converting to string (use modulo and division)"
        ],
        "follow_up": [
            "How would you find all Armstrong numbers up to N?",
            "What is the largest Armstrong number? (There are only 88 Armstrong numbers in base 10)",
            "How would you check for Armstrong numbers in a different base (e.g., base 8)?"
        ],
        "common_mistakes": [
            "Using a fixed power of 3 instead of the actual number of digits (only works for 3-digit numbers)",
            "Not handling single-digit numbers: all single-digit numbers (1-9) are Armstrong numbers",
            "Integer conversion issues when extracting digits — use modulo 10 and integer division"
        ],
        "edge_cases": [
            "n = 1 → True (1^1 = 1)",
            "n = 153 → True (1^3+5^3+3^3 = 153)",
            "n = 100 → False (1^3+0^3+0^3 = 1, not 100)"
        ]
    },
    42: {
        "takeaway": "**🔑 Key Takeaway:** The sum of first n natural numbers is n*(n+1)/2, giving O(1) time. The recursive approach is O(n) time and O(n) stack space. Always prefer the mathematical formula in interviews unless recursion is specifically required.",
        "interviewer_expects": [
            "Know the Gauss formula: sum = n*(n+1)/2 for O(1) solution",
            "Implement the recursive version and analyze its O(n) stack space",
            "Explain tail recursion and how it can optimize the recursive approach"
        ],
        "follow_up": [
            "What is the sum of squares of first n natural numbers? (n*(n+1)*(2n+1)/6)",
            "What is the sum of cubes of first n natural numbers? ((n*(n+1)/2)^2)",
            "How would you compute the sum of an arithmetic progression with first term a and common difference d?"
        ],
        "common_mistakes": [
            "Using a loop or recursion when the O(1) formula n*(n+1)/2 is available",
            "Integer overflow for large n: n*(n+1) can overflow 32-bit int — use 64-bit or divide first",
            "Off-by-one: sum of first n natural numbers starts from 1, not 0"
        ],
        "edge_cases": [
            "n = 0 → sum = 0",
            "n = 1 → sum = 1",
            "Large n → use the formula to avoid overflow and O(n) time"
        ]
    },
    44: {
        "takeaway": "**🔑 Key Takeaway:** Matrix addition requires both matrices to have the same dimensions. The result matrix C[i][j] = A[i][j] + B[i][j]. Time complexity is O(m*n) where m and n are the matrix dimensions.",
        "interviewer_expects": [
            "Validate that both matrices have the same dimensions before adding",
            "Use list comprehension or numpy for clean, efficient implementation",
            "Know that matrix addition is commutative (A+B = B+A) and associative"
        ],
        "follow_up": [
            "How would you multiply two matrices? What is the time complexity?",
            "How does Strassen's algorithm improve matrix multiplication from O(n^3) to O(n^2.81)?",
            "How would you transpose a matrix in-place?"
        ],
        "common_mistakes": [
            "Not checking that matrices have the same dimensions before adding",
            "Confusing matrix addition with matrix multiplication",
            "Modifying the input matrices instead of creating a new result matrix"
        ],
        "edge_cases": [
            "1x1 matrices → simple scalar addition",
            "Matrices with zeros → result equals the other matrix",
            "Matrices with negative numbers → subtraction-like behavior"
        ]
    },
    46: {
        "takeaway": "**🔑 Key Takeaway:** Tail recursion passes the accumulated result as a parameter, allowing compilers/interpreters to optimize it into a loop (tail call optimization). Python doesn't support TCO natively, but the pattern is important for functional programming and interviews.",
        "interviewer_expects": [
            "Explain what makes a recursive call 'tail recursive' (the recursive call is the last operation)",
            "Know that Python doesn't optimize tail calls — stack overflow still possible for large n",
            "Compare tail recursion with regular recursion in terms of stack frame usage"
        ],
        "follow_up": [
            "Which languages support tail call optimization (TCO)? (Scheme, Haskell, Scala, some JS engines)",
            "How would you convert a non-tail-recursive function to tail-recursive form?",
            "What is continuation-passing style (CPS) and how does it relate to tail recursion?"
        ],
        "common_mistakes": [
            "Thinking Python optimizes tail calls — it does NOT, so stack overflow is still possible",
            "Not passing the accumulator correctly, causing wrong results",
            "Confusing tail recursion with memoization — they solve different problems"
        ],
        "edge_cases": [
            "n = 0 → accumulator should be returned as-is (base case)",
            "n = 1 → accumulator + 1",
            "Large n → will still cause RecursionError in Python despite tail-recursive form"
        ]
    },
    48: {
        "takeaway": "**🔑 Key Takeaway:** Palindrome check with two pointers runs in O(n) time and O(1) space. For the 'valid palindrome' variant (LeetCode 125), skip non-alphanumeric characters and compare case-insensitively.",
        "interviewer_expects": [
            "Implement two-pointer approach for O(1) space (not string reversal which is O(n))",
            "Handle the real-world variant: ignore spaces, punctuation, and case",
            "Know how to check palindrome for numbers without converting to string"
        ],
        "follow_up": [
            "How would you check if a linked list is a palindrome in O(n) time and O(1) space?",
            "What is the minimum number of deletions to make a string a palindrome?",
            "How would you find all palindromic substrings of a string?"
        ],
        "common_mistakes": [
            "Using s == s[::-1] which is O(n) space — mention two-pointer as the O(1) alternative",
            "Not handling case sensitivity: 'Racecar' should be a palindrome",
            "Not handling non-alphanumeric characters for the LeetCode 125 variant"
        ],
        "edge_cases": [
            "Empty string → True",
            "Single character → True",
            "'A man, a plan, a canal: Panama' → True (after removing non-alphanumeric and lowercasing)"
        ]
    },
    50: {
        "takeaway": "**🔑 Key Takeaway:** Binary to decimal conversion uses positional notation: each bit contributes 2^position. Process from right to left (LSB to MSB) or use Horner's method (left to right) for cleaner code. Python's int(binary_str, 2) handles this natively.",
        "interviewer_expects": [
            "Implement the manual conversion using powers of 2 or Horner's method",
            "Know Python's built-in: int('1010', 2) = 10",
            "Handle both string input ('1010') and integer input (1010)"
        ],
        "follow_up": [
            "How would you convert decimal to binary without built-in functions?",
            "How would you convert between any two bases (e.g., octal to hexadecimal)?",
            "How would you add two binary numbers represented as strings?"
        ],
        "common_mistakes": [
            "Processing bits in the wrong order (MSB vs LSB confusion)",
            "Not handling leading zeros in the binary string",
            "Forgetting that int('1010', 2) is the Pythonic way — mention it even if implementing manually"
        ],
        "edge_cases": [
            "'0' → 0",
            "'1' → 1",
            "'0000' → 0 (leading zeros should be handled)"
        ]
    },
    52: {
        "takeaway": "**🔑 Key Takeaway:** Checking vowel/consonant membership is O(1) using a set lookup. Store vowels in a set {'a','e','i','o','u'} for O(1) average lookup vs O(n) for list/string search. Always handle case normalization.",
        "interviewer_expects": [
            "Use a set for O(1) lookup instead of a list or string comparison",
            "Handle both uppercase and lowercase by converting to lowercase first",
            "Handle non-alphabetic characters (digits, spaces) — clarify expected behavior"
        ],
        "follow_up": [
            "How would you count the number of vowels and consonants in a string?",
            "How would you remove all vowels from a string?",
            "How would you check if a string has more vowels than consonants?"
        ],
        "common_mistakes": [
            "Using a list ['a','e','i','o','u'] instead of a set — list lookup is O(n), set is O(1)",
            "Not normalizing case before checking — 'A' is a vowel but 'A' not in {'a','e','i','o','u'}",
            "Not handling non-alphabetic characters — digits and spaces are neither vowels nor consonants"
        ],
        "edge_cases": [
            "Uppercase letters: 'A', 'E' → vowels (after lowercasing)",
            "Non-alphabetic characters: '1', ' ', '!' → neither vowel nor consonant",
            "Empty string → handle gracefully"
        ]
    },
    54: {
        "takeaway": "**🔑 Key Takeaway:** An automorphic number's square ends with the number itself (e.g., 5^2 = 25, 6^2 = 36, 25^2 = 625). Check by computing n^2 and verifying that n^2 % (10^d) == n, where d is the number of digits in n.",
        "interviewer_expects": [
            "Compute n^2 and check if it ends with n using modulo: n*n % (10**len(str(n))) == n",
            "Know examples: 1, 5, 6, 25, 76, 376 are automorphic numbers",
            "Implement without converting to string using mathematical modulo"
        ],
        "follow_up": [
            "How would you find all automorphic numbers up to N?",
            "What is the connection between automorphic numbers and the last digits of powers?",
            "Are there automorphic numbers in other bases? How would you check?"
        ],
        "common_mistakes": [
            "Checking if n ends with n^2 instead of n^2 ends with n",
            "Using string comparison instead of the modulo approach",
            "Not handling n=0 or n=1 (both are automorphic: 0^2=0, 1^2=1)"
        ],
        "edge_cases": [
            "n = 0 → True (0^2 = 0, ends with 0)",
            "n = 1 → True (1^2 = 1, ends with 1)",
            "n = 5 → True (5^2 = 25, ends with 5)"
        ]
    },
    56: {
        "takeaway": "**🔑 Key Takeaway:** In Python, ord(char) returns the ASCII/Unicode value and chr(value) converts back to a character. ASCII values: 'A'=65, 'Z'=90, 'a'=97, 'z'=122, '0'=48, '9'=57. These are fundamental for character manipulation problems.",
        "interviewer_expects": [
            "Know ord() and chr() functions and common ASCII values by heart",
            "Use ASCII arithmetic: 'a' + i = chr(ord('a') + i) to generate alphabet sequences",
            "Understand the difference between ASCII (128 chars) and Unicode (1M+ chars)"
        ],
        "follow_up": [
            "How would you encode a string using Caesar cipher using ASCII arithmetic?",
            "How would you check if a character is uppercase/lowercase using ASCII values?",
            "What is the difference between ASCII and UTF-8 encoding?"
        ],
        "common_mistakes": [
            "Confusing ord() and chr() — ord() takes a char and returns int, chr() takes int and returns char",
            "Assuming ASCII when the problem involves Unicode characters (emojis, accented letters)",
            "Off-by-one in Caesar cipher: wrapping around from 'z' back to 'a' requires modulo"
        ],
        "edge_cases": [
            "Space character ' ' → ASCII 32",
            "Newline '\\n' → ASCII 10",
            "Unicode characters beyond ASCII range → ord() still works but values > 127"
        ]
    },
    58: {
        "takeaway": "**🔑 Key Takeaway:** Removing non-alphabetic characters can be done with regex (re.sub), filter with isalpha(), or a list comprehension. All approaches are O(n). Regex is concise but has overhead; the filter approach is more readable.",
        "interviewer_expects": [
            "Know multiple approaches: regex re.sub('[^a-zA-Z]', '', s), filter, and list comprehension",
            "Understand that str.isalpha() returns True only for alphabetic characters",
            "Handle Unicode alphabetic characters if the problem requires it"
        ],
        "follow_up": [
            "How would you remove only digits from a string?",
            "How would you keep only alphanumeric characters (letters and digits)?",
            "How would you implement this without using any built-in string methods?"
        ],
        "common_mistakes": [
            "Using isalnum() instead of isalpha() when only letters (not digits) should be kept",
            "Forgetting that str.isalpha() returns True for Unicode letters too (not just a-z, A-Z)",
            "Modifying a string in-place (strings are immutable in Python — must build a new string)"
        ],
        "edge_cases": [
            "String with only non-alphabetic characters → return empty string",
            "String with only alphabetic characters → return unchanged",
            "Empty string → return empty string"
        ]
    },
    60: {
        "takeaway": "**🔑 Key Takeaway:** Finding the smallest element requires a single O(n) pass, not sorting (O(n log n)). Initialize min_val with the first element (not 0 or infinity) to handle arrays with all negative numbers.",
        "interviewer_expects": [
            "Use a single O(n) linear scan instead of sorting",
            "Initialize min_val = arr[0] (not 0 or float('inf')) to handle all-negative arrays",
            "Know Python's built-in min() function and when to use it vs manual implementation"
        ],
        "follow_up": [
            "How would you find the second smallest element in O(n) time?",
            "How would you find the K smallest elements efficiently using a heap?",
            "How would you find the minimum in a rotated sorted array (LeetCode 153)?"
        ],
        "common_mistakes": [
            "Initializing min_val = 0 — fails for arrays with all positive numbers (e.g., [1,2,3] → returns 0 incorrectly)",
            "Sorting the array to find the minimum — O(n log n) when O(n) is possible",
            "Not handling empty arrays — should raise an error or return None"
        ],
        "edge_cases": [
            "Array with one element → that element is the minimum",
            "Array with all identical elements → return that element",
            "Array with all negative numbers → min() still works correctly"
        ]
    },
    62: {
        "takeaway": "**🔑 Key Takeaway:** Array reversal with two pointers swaps elements from both ends moving inward, achieving O(n) time and O(1) space. Python's arr[::-1] creates a new array (O(n) space), while arr.reverse() is in-place.",
        "interviewer_expects": [
            "Implement in-place reversal with two pointers for O(1) space",
            "Know the difference between arr[::-1] (new array) and arr.reverse() (in-place)",
            "Understand that array reversal is a building block for rotation algorithms"
        ],
        "follow_up": [
            "How would you reverse only a subarray from index i to j?",
            "How does array reversal help in the array rotation problem?",
            "How would you reverse words in a sentence while keeping word order?"
        ],
        "common_mistakes": [
            "Using arr[::-1] when in-place reversal is required (creates a new array)",
            "Wrong loop termination: the loop should run n//2 times, not n times (would reverse twice)",
            "Swapping with a temporary variable when Python allows a, b = b, a"
        ],
        "edge_cases": [
            "Empty array → return as-is",
            "Single element → return as-is",
            "Even vs odd length arrays → both work with the two-pointer approach"
        ]
    },
    64: {
        "takeaway": "**🔑 Key Takeaway:** Python's built-in sort() uses Timsort (O(n log n) worst case, O(n) best case for nearly sorted data). For interviews, know when to use built-in sort vs implementing a specific algorithm like QuickSort or MergeSort.",
        "interviewer_expects": [
            "Know that Python's sort() is Timsort — a hybrid of MergeSort and InsertionSort",
            "Use sorted() for a new sorted list vs sort() for in-place sorting",
            "Know the key parameter for custom sorting: arr.sort(key=lambda x: -x) for descending"
        ],
        "follow_up": [
            "When would you choose QuickSort over MergeSort and vice versa?",
            "How would you sort an array of objects by multiple criteria?",
            "What is the lower bound for comparison-based sorting, and why is O(n log n) optimal?"
        ],
        "common_mistakes": [
            "Using sorted() when in-place sort() is needed (or vice versa)",
            "Forgetting that sort() modifies the original array — use sorted() to preserve the original",
            "Not using the key parameter for custom sorting, writing complex comparators instead"
        ],
        "edge_cases": [
            "Empty array → return []",
            "Already sorted array → Timsort handles this in O(n)",
            "Array with duplicates → stable sort preserves relative order of equal elements"
        ]
    },
    66: {
        "takeaway": "**🔑 Key Takeaway:** Implementing sort without built-ins tests knowledge of sorting algorithms. QuickSort (O(n log n) average, O(n^2) worst) and MergeSort (O(n log n) guaranteed) are the most important. Selection Sort and Insertion Sort are O(n^2) but simple to implement.",
        "interviewer_expects": [
            "Implement at least one O(n log n) algorithm (QuickSort or MergeSort) from scratch",
            "Know the trade-offs: QuickSort is in-place but O(n^2) worst case; MergeSort is stable but O(n) space",
            "Explain the pivot selection strategy for QuickSort (random pivot avoids worst case)"
        ],
        "follow_up": [
            "How would you implement QuickSort with random pivot selection to avoid O(n^2) worst case?",
            "What is the 3-way partition QuickSort and when is it useful (many duplicates)?",
            "How would you sort a nearly sorted array most efficiently?"
        ],
        "common_mistakes": [
            "Choosing a bad pivot (always first/last element) leading to O(n^2) on sorted/reverse-sorted input",
            "Not handling the base case in recursive sorts (array of length 0 or 1)",
            "Confusing in-place QuickSort with the simpler but O(n) space functional version"
        ],
        "edge_cases": [
            "Empty array → return []",
            "Already sorted array → QuickSort degrades to O(n^2) with bad pivot choice",
            "Array with all identical elements → 3-way partition handles this efficiently"
        ]
    },
    68: {
        "takeaway": "**🔑 Key Takeaway:** String replacement can be implemented manually by scanning for the pattern and building the result string. Python's str.replace() is O(n*m) in the worst case. For multiple patterns, use a single-pass approach or regex for efficiency.",
        "interviewer_expects": [
            "Implement manual replacement using string scanning and concatenation",
            "Know that str.replace() replaces all occurrences by default",
            "Use ''.join() for efficient string building instead of += concatenation"
        ],
        "follow_up": [
            "How would you replace multiple different substrings in a single pass?",
            "How does the KMP algorithm speed up pattern matching from O(n*m) to O(n+m)?",
            "How would you implement case-insensitive replacement?"
        ],
        "common_mistakes": [
            "Using string += in a loop (O(n^2) due to string immutability) instead of list + join",
            "Not handling overlapping occurrences correctly",
            "Forgetting to handle the case where old_str is longer than the remaining string"
        ],
        "edge_cases": [
            "Pattern not found → return original string",
            "Empty pattern → behavior is language-specific (Python inserts between every character)",
            "Replacement string contains the pattern → avoid infinite loops in manual implementations"
        ]
    },
    70: {
        "takeaway": "**🔑 Key Takeaway:** Removing spaces can be done with str.replace(' ', ''), str.split() + ''.join(), or a list comprehension. For removing only leading/trailing spaces, use str.strip(). For collapsing multiple spaces to one, use ' '.join(s.split()).",
        "interviewer_expects": [
            "Know the difference between strip() (leading/trailing), replace() (all), and split/join (collapse multiple)",
            "Use ' '.join(s.split()) to normalize multiple spaces to single spaces",
            "Implement manually using a list comprehension for interview clarity"
        ],
        "follow_up": [
            "How would you reverse words in a string while removing extra spaces?",
            "How would you remove only leading spaces without using strip()?",
            "How would you compress multiple consecutive spaces into a single space?"
        ],
        "common_mistakes": [
            "Using strip() when all spaces (not just leading/trailing) should be removed",
            "Using replace(' ', '') when multiple spaces should be collapsed to one (not removed entirely)",
            "Not handling tabs (\\t) and other whitespace characters when the problem requires it"
        ],
        "edge_cases": [
            "String with only spaces → return empty string",
            "String with no spaces → return unchanged",
            "String with multiple consecutive spaces → depends on whether to remove all or collapse"
        ]
    },
    72: {
        "takeaway": "**🔑 Key Takeaway:** Counting inversions (pairs where i<j but arr[i]>arr[j]) can be done in O(n log n) by modifying Merge Sort to count cross-inversions during the merge step. The brute force O(n^2) approach checks all pairs.",
        "interviewer_expects": [
            "Implement the modified Merge Sort approach that counts inversions during merge",
            "Understand that inversions measure how 'unsorted' an array is (0 inversions = sorted)",
            "Know that the count of inversions equals the number of swaps in Bubble Sort"
        ],
        "follow_up": [
            "How does the number of inversions relate to the number of swaps in Bubble Sort?",
            "How would you count inversions using a Binary Indexed Tree (Fenwick Tree)?",
            "What is the maximum number of inversions in an array of n elements? (n*(n-1)/2)"
        ],
        "common_mistakes": [
            "Counting inversions in the wrong direction during merge (left > right, not left >= right)",
            "Not counting all inversions when the left element is greater: all remaining right elements form inversions",
            "Forgetting that the merge step must still correctly sort the array while counting"
        ],
        "edge_cases": [
            "Already sorted array → 0 inversions",
            "Reverse sorted array → maximum inversions: n*(n-1)/2",
            "Array with duplicates → equal elements do NOT form inversions (strict inequality)"
        ]
    },
    74: {
        "takeaway": "**🔑 Key Takeaway:** Finding the longest consecutive sequence uses a hash set for O(1) lookups. Only start counting from elements where n-1 is NOT in the set (sequence starts). This gives O(n) time overall despite the nested loop appearance.",
        "interviewer_expects": [
            "Use a hash set and only start sequences from their beginning element (where n-1 not in set)",
            "Explain why the overall time complexity is O(n) despite the while loop inside the for loop",
            "Know the O(n log n) sorting approach as an alternative"
        ],
        "follow_up": [
            "How would you return the actual consecutive sequence, not just its length?",
            "How would you find the longest consecutive subsequence in a 2D matrix?",
            "What if the array contains duplicates — how does that affect the algorithm?"
        ],
        "common_mistakes": [
            "Starting a new sequence from every element (O(n^2)) instead of only from sequence starts",
            "Using a sorted array approach (O(n log n)) when O(n) hash set approach is expected",
            "Not handling duplicates in the array — convert to set first to remove duplicates"
        ],
        "edge_cases": [
            "Empty array → return 0",
            "Array with one element → return 1",
            "Array with all duplicates [1,1,1] → longest consecutive sequence is 1"
        ]
    },
    76: {
        "takeaway": "**🔑 Key Takeaway:** Checking primality up to sqrt(n) reduces time from O(n) to O(sqrt(n)). Only check divisors up to sqrt(n) because if n = a*b and a > sqrt(n), then b < sqrt(n) (already checked). Also, only check 2 and odd numbers for further optimization.",
        "interviewer_expects": [
            "Implement the O(sqrt(n)) primality test by checking divisors only up to sqrt(n)",
            "Optimize by checking 2 separately, then only odd numbers from 3 to sqrt(n)",
            "Know the Sieve of Eratosthenes for finding all primes up to N in O(n log log n)"
        ],
        "follow_up": [
            "How does the Sieve of Eratosthenes work and what is its time complexity?",
            "How would you find all prime factors of a number?",
            "What is the Miller-Rabin primality test and when is it used?"
        ],
        "common_mistakes": [
            "Not handling edge cases: 1 is NOT prime, 2 IS prime (the only even prime)",
            "Checking divisors up to n instead of sqrt(n) — O(n) when O(sqrt(n)) is possible",
            "Using range(2, n) instead of range(2, int(n**0.5)+1) in the loop"
        ],
        "edge_cases": [
            "n = 1 → False (1 is not prime by definition)",
            "n = 2 → True (the only even prime)",
            "n = 4 → False (2*2 = 4, divisible by 2)"
        ]
    },
    78: {
        "takeaway": "**🔑 Key Takeaway:** Two Sum is solved optimally with a hash map in O(n) time and O(n) space. For each element x, check if (target - x) exists in the map. The two-pointer approach works in O(n) time and O(1) space but requires a sorted array.",
        "interviewer_expects": [
            "Implement the hash map approach: store seen numbers and check for complement",
            "Know the two-pointer approach for sorted arrays as an O(1) space alternative",
            "Handle duplicates and the case where the same element can't be used twice"
        ],
        "follow_up": [
            "How would you solve Three Sum (find all triplets that sum to zero)? (LeetCode 15)",
            "How would you find all pairs that sum to a target, not just one pair?",
            "How would you solve Two Sum if the array is sorted (use two pointers)?"
        ],
        "common_mistakes": [
            "Using the same element twice: if target=6 and arr=[3], you can't use 3+3=6",
            "Returning indices vs values — clarify with the interviewer what the output should be",
            "Using O(n^2) brute force when O(n) hash map solution is expected"
        ],
        "edge_cases": [
            "No valid pair exists → return [] or -1 depending on the problem",
            "Multiple valid pairs → return the first found or all pairs depending on the problem",
            "Array with duplicates: [3,3] with target=6 → valid pair (indices 0 and 1)"
        ]
    },
    80: {
        "takeaway": "**🔑 Key Takeaway:** Fast exponentiation (binary exponentiation) computes x^n in O(log n) time by squaring: x^n = (x^(n/2))^2 for even n, x * x^(n-1) for odd n. This is far better than the O(n) iterative multiplication.",
        "interviewer_expects": [
            "Implement binary exponentiation (fast power) for O(log n) time complexity",
            "Handle negative exponents: x^(-n) = 1 / x^n",
            "Handle edge cases: x^0 = 1, 0^0 is conventionally 1, 0^n = 0 for n > 0"
        ],
        "follow_up": [
            "How would you compute x^n modulo a prime p? (Modular exponentiation)",
            "How does binary exponentiation extend to matrix exponentiation?",
            "How would you compute the nth Fibonacci number using matrix exponentiation in O(log n)?"
        ],
        "common_mistakes": [
            "Using a loop that multiplies x n times — O(n) when O(log n) is achievable",
            "Not handling negative exponents (x^(-n) = 1/x^n)",
            "Integer overflow when computing large powers — use modular arithmetic if required"
        ],
        "edge_cases": [
            "x = 0, n = 0 → conventionally 1 (but mathematically undefined)",
            "x = 0, n > 0 → 0",
            "n < 0 → return 1 / power(x, -n)"
        ]
    },
    82: {
        "takeaway": "**🔑 Key Takeaway:** Decimal to binary conversion uses repeated division by 2, collecting remainders in reverse order. Python's bin(n) returns '0b1010' format. For interview, implement manually using modulo and integer division.",
        "interviewer_expects": [
            "Implement using repeated division by 2 and collecting remainders",
            "Know Python's bin() function and how to strip the '0b' prefix: bin(n)[2:]",
            "Handle negative numbers and zero as special cases"
        ],
        "follow_up": [
            "How would you convert decimal to any base (not just binary)?",
            "How would you add two binary numbers represented as strings?",
            "How would you convert a decimal fraction (like 0.5) to binary?"
        ],
        "common_mistakes": [
            "Forgetting to reverse the collected remainders (they come out LSB first)",
            "Not handling n=0 as a special case (the loop never executes, result would be empty)",
            "Confusing bin() output format: bin(10) = '0b1010', not '1010'"
        ],
        "edge_cases": [
            "n = 0 → '0' (special case, loop doesn't execute)",
            "n = 1 → '1'",
            "Negative numbers → handle sign separately or use two's complement"
        ]
    },
    84: {
        "takeaway": "**🔑 Key Takeaway:** Binary Search requires a SORTED array and achieves O(log n) time by halving the search space each iteration. The key is correctly updating left and right pointers to avoid infinite loops. Use mid = left + (right-left)//2 to prevent integer overflow.",
        "interviewer_expects": [
            "Implement iterative binary search with correct boundary conditions (left <= right)",
            "Use mid = left + (right-left)//2 instead of (left+right)//2 to prevent overflow",
            "Know the variants: find first occurrence, last occurrence, and insertion position"
        ],
        "follow_up": [
            "How would you find the first and last position of a target in a sorted array (LeetCode 34)?",
            "How would you search in a rotated sorted array (LeetCode 33)?",
            "How would you apply binary search to find the square root of a number?"
        ],
        "common_mistakes": [
            "Using left < right instead of left <= right, missing the case where target is at the last position",
            "Integer overflow with mid = (left+right)//2 for large arrays — use left + (right-left)//2",
            "Infinite loop when left and right don't converge — ensure left or right always changes"
        ],
        "edge_cases": [
            "Target not in array → return -1",
            "Array with one element → check if it equals target",
            "Target at the first or last position → boundary conditions must handle this"
        ]
    },
    86: {
        "takeaway": "**🔑 Key Takeaway:** Kadane's Algorithm finds the maximum subarray sum in O(n) time and O(1) space. The key insight: at each position, either extend the current subarray or start a new one. max_ending_here = max(arr[i], max_ending_here + arr[i]).",
        "interviewer_expects": [
            "Implement Kadane's algorithm correctly and explain the DP recurrence",
            "Handle the all-negative array case: return the maximum single element, not 0",
            "Know the variant: return the actual subarray indices, not just the sum"
        ],
        "follow_up": [
            "How would you find the maximum subarray product (LeetCode 152)?",
            "How would you find the maximum sum circular subarray (LeetCode 918)?",
            "How would you extend Kadane's to 2D (maximum sum rectangle in a matrix)?"
        ],
        "common_mistakes": [
            "Initializing max_sum = 0 — fails for all-negative arrays (should be arr[0] or -infinity)",
            "Resetting current_sum to 0 instead of arr[i] when starting a new subarray",
            "Not tracking the start and end indices when the problem asks for the actual subarray"
        ],
        "edge_cases": [
            "All negative numbers [-3,-1,-2] → return -1 (the maximum single element)",
            "Single element array → return that element",
            "All zeros → return 0"
        ]
    },
    88: {
        "takeaway": "**🔑 Key Takeaway:** Swapping without a temp variable can use arithmetic (a=a+b; b=a-b; a=a-b) or XOR (a^=b; b^=a; a^=b). Python's tuple swap (a,b = b,a) is the most Pythonic. The arithmetic method can overflow; XOR doesn't work when a and b are the same variable.",
        "interviewer_expects": [
            "Know all three methods: arithmetic, XOR, and Python tuple swap",
            "Explain the overflow risk with arithmetic method for large integers",
            "Know that XOR swap fails when a and b point to the same memory location (a ^= a = 0)"
        ],
        "follow_up": [
            "Why does XOR swap fail when both variables point to the same memory location?",
            "In what scenarios would you actually need to swap without a temp variable in production?",
            "How would you swap two elements in an array without a temp variable?"
        ],
        "common_mistakes": [
            "XOR swap with same variable: if a and b are the same, a ^= b sets a to 0 (data loss)",
            "Arithmetic overflow: a+b can overflow for large integers in languages with fixed-size ints",
            "Forgetting that Python's a, b = b, a is the cleanest solution and uses a temp tuple internally"
        ],
        "edge_cases": [
            "a == b → all methods work correctly (result is the same values)",
            "a and b are the same variable/reference → XOR swap fails (sets to 0)",
            "Large integers → arithmetic method may overflow in C/Java (not Python)"
        ]
    },
    90: {
        "takeaway": "**🔑 Key Takeaway:** Finding the largest element requires a single O(n) linear scan. Initialize max_val = arr[0] (not 0 or -infinity) to correctly handle all-negative arrays. Python's max() function does this in one line.",
        "interviewer_expects": [
            "Use a single O(n) pass instead of sorting (O(n log n))",
            "Initialize max_val = arr[0] to handle arrays with all negative numbers",
            "Know the variant: find the Kth largest element using a min-heap of size K"
        ],
        "follow_up": [
            "How would you find the Kth largest element in O(n) average time using QuickSelect?",
            "How would you find the largest element in a stream of numbers?",
            "How would you find the second largest element without sorting?"
        ],
        "common_mistakes": [
            "Initializing max_val = 0 — fails for arrays with all negative numbers",
            "Sorting the array to find the maximum — O(n log n) when O(n) is possible",
            "Not handling empty arrays — should raise an error or return None"
        ],
        "edge_cases": [
            "Array with one element → that element is the maximum",
            "Array with all identical elements → return that element",
            "Array with all negative numbers → return the least negative (closest to 0)"
        ]
    },
    92: {
        "takeaway": "**🔑 Key Takeaway:** String compression (run-length encoding) replaces consecutive repeated characters with the character followed by its count. Only compress if it reduces length. Use a two-pointer or single-pass approach for O(n) time and O(1) extra space.",
        "interviewer_expects": [
            "Implement run-length encoding: 'aabccc' → 'a2bc3' (skip count of 1)",
            "Handle the case where compression doesn't reduce length — return original",
            "Know the in-place variant (LeetCode 443) that modifies the array with O(1) space"
        ],
        "follow_up": [
            "How would you decompress a run-length encoded string?",
            "How would you implement LZW compression (used in GIF format)?",
            "How would you compress a string in-place without extra space (LeetCode 443)?"
        ],
        "common_mistakes": [
            "Including count '1' for single characters (e.g., 'abc' → 'a1b1c1' instead of 'abc')",
            "Not handling the last group of characters after the loop ends",
            "Returning the compressed string even when it's longer than the original"
        ],
        "edge_cases": [
            "No consecutive repeats 'abc' → return 'abc' (compression doesn't help)",
            "All same characters 'aaaa' → 'a4'",
            "Empty string → return empty string"
        ]
    },
    94: {
        "takeaway": "**🔑 Key Takeaway:** The Dutch National Flag algorithm sorts an array of 0s, 1s, and 2s in O(n) time and O(1) space using three pointers (low, mid, high). It's a single-pass algorithm that partitions the array into three sections.",
        "interviewer_expects": [
            "Implement the three-pointer approach: low (0s boundary), mid (current), high (2s boundary)",
            "Know that mid advances when arr[mid]=1, swaps with low when arr[mid]=0, swaps with high when arr[mid]=2",
            "Explain why mid doesn't advance after swapping with high (the swapped element is unprocessed)"
        ],
        "follow_up": [
            "How would you extend this to sort an array with 4 distinct values?",
            "How does the Dutch National Flag relate to the partition step in QuickSort?",
            "How would you sort an array of 0s and 1s (two-color flag) in O(n) time?"
        ],
        "common_mistakes": [
            "Advancing mid after swapping with high — the element swapped from high is unprocessed",
            "Using a counting sort approach (count 0s, 1s, 2s then fill) — valid but misses the point of the algorithm",
            "Wrong pointer initialization: low=0, mid=0, high=n-1 (not n)"
        ],
        "edge_cases": [
            "Array with only one value [0,0,0] → no swaps needed",
            "Already sorted array → algorithm still works correctly in O(n)",
            "Array with two elements → handles correctly with the three-pointer approach"
        ]
    },
    97: {
        "takeaway": "**🔑 Key Takeaway:** Wildcard pattern matching with DP fills a table where dp[i][j] = True if pattern[0..i-1] matches string[0..j-1]. The '*' case is the key: it can match empty (dp[i-1][j]) or one more char (dp[i][j-1]).",
        "interviewer_expects": [
            "Build the DP table with correct initialization and transitions for '?', '*', and literal chars",
            "Optimize space from O(n*m) to O(n) using a rolling array",
            "Know the greedy two-pointer approach as an alternative to DP"
        ],
        "follow_up": [
            "How does this differ from regular expression matching where '*' means 'zero or more of the preceding element'?",
            "Can you solve wildcard matching iteratively without recursion?",
            "How would you handle a pattern with multiple consecutive '*' characters?"
        ],
        "common_mistakes": [
            "Not initializing dp[i][0] correctly: True only if all pattern chars up to i are '*'",
            "Confusing the two '*' transitions: dp[i-1][j] (match empty) and dp[i][j-1] (match one more)",
            "Not handling the case where pattern is longer than string"
        ],
        "edge_cases": [
            "Pattern '***' matches any string including empty",
            "Empty pattern matches only empty string",
            "Pattern with no wildcards → exact string match"
        ]
    },
    99: {
        "takeaway": "**🔑 Key Takeaway:** Matrix multiplication of A(m x n) and B(n x p) produces C(m x p) where C[i][j] = sum(A[i][k]*B[k][j] for k in range(n)). Time complexity is O(m*n*p). Strassen's algorithm reduces this to O(n^2.81) for square matrices.",
        "interviewer_expects": [
            "Implement the standard O(m*n*p) triple nested loop correctly",
            "Validate that the number of columns in A equals the number of rows in B",
            "Know that matrix multiplication is NOT commutative (A*B != B*A in general)"
        ],
        "follow_up": [
            "How does Strassen's algorithm reduce matrix multiplication complexity?",
            "How would you multiply a chain of matrices optimally (Matrix Chain Multiplication DP)?",
            "How would you compute the Nth power of a matrix efficiently?"
        ],
        "common_mistakes": [
            "Not validating dimensions: A's columns must equal B's rows",
            "Confusing row and column indices in the inner loop",
            "Assuming matrix multiplication is commutative — it is NOT (A*B != B*A)"
        ],
        "edge_cases": [
            "Identity matrix multiplication → result equals the other matrix",
            "1x1 matrices → scalar multiplication",
            "Incompatible dimensions → raise ValueError"
        ]
    },
    101: {
        "takeaway": "**🔑 Key Takeaway:** Recursive Fibonacci without memoization is O(2^n) due to overlapping subproblems. Adding memoization (top-down DP) reduces it to O(n) time and O(n) space. This problem perfectly illustrates why DP is needed for recursive problems with overlapping subproblems.",
        "interviewer_expects": [
            "Explain why naive recursion is O(2^n) by drawing the recursion tree",
            "Implement memoization to reduce to O(n) time",
            "Know that iterative DP (bottom-up) achieves O(n) time and O(1) space"
        ],
        "follow_up": [
            "How would you compute the Nth Fibonacci number in O(log n) using matrix exponentiation?",
            "What is the closed-form formula for Fibonacci (Binet's formula) and why isn't it used in practice?",
            "How does memoization differ from tabulation (bottom-up DP)?"
        ],
        "common_mistakes": [
            "Using naive recursion for large n — causes exponential time and stack overflow",
            "Forgetting base cases: fib(0) = 0, fib(1) = 1 (not fib(1) = 1, fib(2) = 1)",
            "Not using @functools.lru_cache or a manual memo dict for memoization"
        ],
        "edge_cases": [
            "n = 0 → 0",
            "n = 1 → 1",
            "Large n → use memoization or iterative approach to avoid stack overflow"
        ]
    }
}

def build_addition_lines(data):
    """Build the lines to append to a markdown cell's source array."""
    lines = []
    
    # Key Takeaway line
    lines.append("\n")
    lines.append("\n")
    lines.append("---\n")
    lines.append("\n")
    lines.append(data["takeaway"] + "\n")
    
    # Interviewer Expects
    lines.append("\n")
    lines.append("**⚡ Interviewer Expects:**\n")
    for bullet in data["interviewer_expects"]:
        lines.append(f"- {bullet}\n")
    
    # Follow-up Questions
    lines.append("\n")
    lines.append("**🔍 Follow-up Questions:**\n")
    for i, q in enumerate(data["follow_up"], 1):
        lines.append(f"{i}. {q}\n")
    
    # Common Mistakes
    lines.append("\n")
    lines.append("**⚠️ Common Mistakes:**\n")
    for mistake in data["common_mistakes"]:
        lines.append(f"- {mistake}\n")
    
    # Edge Cases
    lines.append("\n")
    lines.append("**🧠 Edge Cases / Pitfalls:**\n")
    for i, ec in enumerate(data["edge_cases"]):
        if i < len(data["edge_cases"]) - 1:
            lines.append(f"- {ec}\n")
        else:
            lines.append(f"- {ec}")  # Last line has no trailing newline
    
    return lines

# Process each cell
cells = notebook['cells']
modified_count = 0

for cell_idx, data in additions.items():
    cell = cells[cell_