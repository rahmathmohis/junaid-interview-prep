# Python Interview Q&A - Complete Guide

## Interview Preparation Guide for Campus Placement
**Dayanand Sagar Engineering - 4th Year**

---

## 📑 Table of Contents

**Legend:** 🟢 Easy | 🟡 Medium | 🔴 Hard | ⏱️ Estimated Time

### BASIC LEVEL (Q1-Q20) ⏱️ 80-100 min
1. [🟢 What is Python?](#q1-what-is-python) ⏱️ 4 min
2. [🟢 Python Features](#q2-python-features) ⏱️ 5 min
3. [🟢 Interpreted vs Compiled](#q3-interpreted-vs-compiled) ⏱️ 5 min
4. [🟢 Python Data Types](#q4-python-data-types) ⏱️ 5 min
5. [🟢 List vs Tuple](#q5-list-vs-tuple) ⏱️ 5 min
6. [🟢 Dictionary and Set](#q6-dictionary-and-set) ⏱️ 5 min
7. [🟢 Mutable vs Immutable](#q7-mutable-vs-immutable) ⏱️ 5 min
8. [🟢 Pass by Reference or Value?](#q8-pass-by-reference-or-value) ⏱️ 5 min
9. [🟢 *args and **kwargs](#q9-args-and-kwargs) ⏱️ 5 min
10. [🟢 Lambda Functions](#q10-lambda-functions) ⏱️ 4 min
11. [🟢 List Comprehension](#q11-list-comprehension) ⏱️ 5 min
12. [🟢 Map, Filter, Reduce](#q12-map-filter-reduce) ⏱️ 5 min
13. [🟢 Modules and Packages](#q13-modules-and-packages) ⏱️ 5 min
14. [🟢 Exception Handling](#q14-exception-handling) ⏱️ 5 min
15. [🟢 File Operations](#q15-file-operations) ⏱️ 5 min
16. [🟢 `is` vs `==`](#q16-is-vs) ⏱️ 4 min
17. [🟢 Global vs Local Variables](#q17-global-vs-local-variables) ⏱️ 4 min
18. [🟢 `range()` Deep Dive & Performance](#q18-range-deep-dive--performance) ⏱️ 4 min
19. [🟢 String Methods](#q19-string-methods) ⏱️ 5 min
20. [🟢 `break`, `continue`, `pass`](#q20-break-continue-pass) ⏱️ 4 min

### INTERMEDIATE LEVEL (Q21-Q45) ⏱️ 115-135 min
21. [🟡 Decorators](#q21-decorators) ⏱️ 6 min
22. [🟡 Generators and Yield](#q22-generators-and-yield) ⏱️ 6 min
23. [🟡 Iterators and Iterables](#q23-iterators-and-iterables) ⏱️ 5 min
24. [🟡 Context Managers](#q24-context-managers) ⏱️ 5 min
25. [🟡 Shallow vs Deep Copy](#q25-shallow-vs-deep-copy) ⏱️ 5 min
26. [🟡 `__init__` vs `__new__`](#q26-__init__-vs-__new__) ⏱️ 5 min
27. [🟡 Pickling and Unpickling](#q27-pickling-and-unpickling) ⏱️ 5 min
28. [🟡 Multithreading vs Multiprocessing](#q28-multithreading-vs-multiprocessing) ⏱️ 6 min
29. [🟡 GIL (Global Interpreter Lock)](#q29-gil-global-interpreter-lock) ⏱️ 5 min
30. [🟡 Monkey Patching](#q30-monkey-patching) ⏱️ 4 min
31. [🟡 Static, Class, Instance Methods](#q31-static-class-instance-methods) ⏱️ 5 min
32. [🟡 Property Decorator](#q32-property-decorator) ⏱️ 5 min
33. [🟡 Python Memory Management](#q33-python-memory-management) ⏱️ 6 min
34. [🟡 Garbage Collection](#q34-garbage-collection) ⏱️ 5 min
35. [🟡 Regular Expressions](#q35-regular-expressions) ⏱️ 5 min
36. [🟡 `zip()` and `enumerate()`](#q36-zip-and-enumerate) ⏱️ 4 min
37. [🟡 `any()` and `all()`](#q37-any-and-all) ⏱️ 4 min
38. [🟡 List Slicing](#q38-list-slicing) ⏱️ 5 min
39. [🟡 Namespace and Scope](#q39-namespace-and-scope) ⏱️ 5 min
40. [🟡 `__str__` vs `__repr__`](#q40-__str__-vs-__repr__) ⏱️ 4 min
41. [🟡 JSON Operations](#q41-json-operations) ⏱️ 5 min
42. [🟡 Virtual Environment](#q42-virtual-environment) ⏱️ 5 min
43. [🟡 `*` and `/` in Function Parameters](#q43--and--in-function-parameters) ⏱️ 4 min
44. [🟡 Collections Module](#q44-collections-module) ⏱️ 5 min
45. [🟡 asyncio and Coroutines](#q45-asyncio-and-coroutines) ⏱️ 6 min

### ADVANCED LEVEL (Q46-Q60) ⏱️ 75-90 min
46. [🔴 Metaclasses](#q46-metaclasses) ⏱️ 6 min
47. [🔴 Descriptors](#q47-descriptors) ⏱️ 6 min
48. [🔴 Abstract Base Classes](#q48-abstract-base-classes) ⏱️ 5 min
49. [🔴 Method Resolution Order (MRO)](#q49-method-resolution-order-mro) ⏱️ 5 min
50. [🔴 Type Hints and Annotations](#q50-type-hints-and-annotations) ⏱️ 5 min
51. [🔴 Context Manager Protocol](#q51-context-manager-protocol) ⏱️ 5 min
52. [🔴 `__slots__`](#q52-__slots__) ⏱️ 5 min
53. [🔴 Weak References](#q53-weak-references) ⏱️ 5 min
54. [🔴 Python Optimization](#q54-python-optimization) ⏱️ 6 min
55. [🔴 Circular Imports](#q55-circular-imports) ⏱️ 5 min
56. [🔴 Context Variables](#q56-context-variables) ⏱️ 5 min
57. [🔴 Data Classes](#q57-data-classes) ⏱️ 5 min
58. [🔴 f-strings vs format()](#q58-f-strings-vs-format) ⏱️ 4 min
59. [🔴 EAFP vs LBYL](#q59-eafp-vs-lbyl) ⏱️ 5 min
60. [🔴 Python Design Patterns](#q60-python-design-patterns) ⏱️ 6 min

### Quick Reference Sections
- [📊 Key Comparison Tables](#-key-comparison-tables)
- [🎯 Top 15 Most Asked Questions](#-top-15-most-asked-questions)
- [📝 Python Syntax Cheat Sheet](#-python-syntax-cheat-sheet)
- [💡 Interview Tips](#-interview-tips)

---

## BASIC LEVEL QUESTIONS

### Q1. What is Python? 🟢

**Definition:**
Python is a high-level, interpreted, object-oriented programming language known for its simplicity and readability. Created by Guido van Rossum in 1991, Python emphasizes code readability with significant whitespace (indentation).

**Why it matters:**
Python is one of the most popular languages for web development, data science, machine learning, automation, and scripting. Understanding its philosophy helps in writing Pythonic code.

**Key Features:**
```python
# Simple and readable syntax
def greet(name):
    return f"Hello, {name}!"

# Dynamic typing - no need to declare types
x = 10        # int
x = "hello"   # now string - perfectly valid

# Multiple paradigms supported
# 1. Procedural
def calculate_sum(a, b):
    return a + b

# 2. Object-Oriented
class Calculator:
    def add(self, a, b):
        return a + b

# 3. Functional
numbers = [1, 2, 3, 4, 5]
squares = list(map(lambda x: x**2, numbers))
```

**Python Philosophy (Zen of Python):**
```python
import this  # Try this in Python interpreter!
# Beautiful is better than ugly
# Explicit is better than implicit
# Simple is better than complex
# Readability counts
```

**Key Takeaway:**
Python prioritizes readability, simplicity, and versatility - making it ideal for beginners and experts alike.

**⚡ Interviewer Expects:**
- Mention the Zen of Python (import this) and Python's design philosophy
- Highlight key use cases: web dev, data science, ML, automation, scripting
- Mention CPython as the reference implementation

**🔍 Follow-up Questions:**
1. What is the difference between Python 2 and Python 3?
2. What is CPython and how does it differ from PyPy?
3. Why is Python slow compared to C/C++, and how do you mitigate it?

**⚠️ Common Mistakes:**
- Saying Python is "only for beginners" — it's used in production at Google, Netflix, NASA
- Forgetting to mention that Python is both interpreted AND compiled (to bytecode)

**🧠 Edge Cases / Pitfalls:**
- Python is dynamically typed but NOT weakly typed — `"1" + 1` raises TypeError
- Python's "everything is an object" means even functions and classes are objects

---

### Q2. Python Features 🟢

**Definition:**
Python offers numerous features that make it popular and efficient for various applications.

**Key Features:**

1. **Easy to Learn and Read**
```python
# Python code reads like English
if age >= 18:
    print("You can vote")
```

2. **Interpreted Language**
```python
# No compilation needed, runs line by line
print("Hello")  # Executed immediately
```

3. **Dynamically Typed**
```python
x = 10      # int
x = "text"  # now string - no error
```

4. **Extensive Standard Library**
```python
import datetime, os, sys, json, re, math
# Rich built-in modules for common tasks
```

5. **Cross-Platform**
```python
# Same code runs on Windows, Mac, Linux
import platform
print(platform.system())  # Windows/Linux/Darwin
```

6. **Object-Oriented**
```python
class Dog:
    def __init__(self, name):
        self.name = name
    
    def bark(self):
        return f"{self.name} says woof!"
```

7. **Large Community and Libraries**
```python
# Rich ecosystem: numpy, pandas, flask, django, tensorflow
import numpy as np
import pandas as pd
```

**Key Takeaway:**
Python combines simplicity, power, and versatility with a rich ecosystem, making it suitable for diverse applications.

**⚡ Interviewer Expects:**
- Name at least 5-6 features with brief explanations
- Mention dynamic typing, interpreted nature, and GC
- Show awareness of Python's ecosystem (pip, PyPI, virtual environments)

**🔍 Follow-up Questions:**
1. What does "batteries included" mean in Python?
2. How does Python's dynamic typing differ from static typing?
3. What are Python's weaknesses compared to other languages?

**⚠️ Common Mistakes:**
- Listing features without explaining WHY they matter
- Confusing "dynamically typed" with "weakly typed"

**🧠 Edge Cases / Pitfalls:**
- Python's "easy to learn" doesn't mean "easy to master" — advanced features like metaclasses, descriptors, and async are complex
- Dynamic typing can hide bugs that static typing would catch at compile time

---

### Q3. Interpreted vs Compiled 🟢

**Definition:**
- **Interpreted**: Code executed line by line by an interpreter (Python, JavaScript)
- **Compiled**: Code translated to machine code before execution (C, C++, Java)

**Why it matters:**
Understanding execution models helps in debugging, optimization, and choosing the right language for specific tasks.

**Comparison:**

| Aspect | Interpreted (Python) | Compiled (C/C++) |
|--------|---------------------|------------------|
| **Execution** | Line by line | All at once after compilation |
| **Speed** | Slower | Faster |
| **Debugging** | Easier (immediate feedback) | Harder (must recompile) |
| **Portability** | High (interpreter needed) | Low (platform-specific binary) |
| **Error Detection** | Runtime | Compile-time |

**Python Execution Process:**
```python
# 1. Source Code (.py file)
def add(a, b):
    return a + b

# 2. Bytecode (.pyc file) - automatically created
# Python compiles to bytecode first

# 3. Python Virtual Machine (PVM)
# Interprets bytecode and executes

# 4. Output
result = add(5, 3)
```

**Example:**
```python
# Error caught at runtime in Python
def divide(a, b):
    return a / b

# No error until this line executes
result = divide(10, 0)  # ZeroDivisionError at runtime

# In compiled language like C:
# Error might be caught at compile time or runtime depending on scenario
```

**Key Takeaway:**
Python is interpreted (with bytecode compilation), offering flexibility and ease of development at the cost of execution speed.

**⚡ Interviewer Expects:**
- Explain the two-step process: source → bytecode (.pyc) → PVM execution
- Mention that Python IS compiled (to bytecode), just not to machine code
- Discuss trade-offs: development speed vs runtime speed

**🔍 Follow-up Questions:**
1. What is a `.pyc` file and where is it stored?
2. How does PyPy differ from CPython in terms of execution?
3. Can Python code be compiled to machine code? (Cython, Nuitka)

**⚠️ Common Mistakes:**
- Saying Python is "purely interpreted" — it compiles to bytecode first
- Not knowing what the Python Virtual Machine (PVM) is

**🧠 Edge Cases / Pitfalls:**
- Java is also compiled to bytecode (JVM) — the key difference is JIT compilation
- Python's bytecode is NOT portable across Python versions

---

### Q4. Python Data Types 🟢

**Definition:**
Python has several built-in data types to store different kinds of values. Python is dynamically typed - type is determined at runtime.

**Built-in Data Types:**

```python
# 1. Numeric Types
integer = 10                    # int
floating = 10.5                 # float
complex_num = 3 + 4j           # complex

# 2. Sequence Types
string = "Hello"               # str (immutable)
list_data = [1, 2, 3]         # list (mutable)
tuple_data = (1, 2, 3)        # tuple (immutable)

# 3. Set Types
set_data = {1, 2, 3}          # set (mutable, unique)
frozen = frozenset([1, 2])    # frozenset (immutable)

# 4. Mapping Type
dictionary = {"key": "value"}  # dict (mutable)

# 5. Boolean Type
is_valid = True                # bool

# 6. None Type
nothing = None                 # NoneType

# 7. Binary Types
byte_data = b"hello"           # bytes (immutable)
bytearray_data = bytearray(5)  # bytearray (mutable)
```

**Type Checking:**
```python
x = 10
print(type(x))        # <class 'int'>
print(isinstance(x, int))  # True

# Dynamic typing
x = "hello"
print(type(x))        # <class 'str'>
```

**Type Conversion:**
```python
# Implicit
x = 10
y = 5.5
result = x + y  # 15.5 (int promoted to float)

# Explicit
num_str = "100"
num_int = int(num_str)      # 100
num_float = float(num_str)  # 100.0
str_num = str(123)          # "123"
```

**Key Takeaway:**
Python offers rich built-in data types with dynamic typing, automatic type conversion, and easy type checking.

**⚡ Interviewer Expects:**
- List all major categories: numeric, sequence, mapping, set, boolean, None, binary
- Explain dynamic typing with an example
- Know `type()` vs `isinstance()` difference

**🔍 Follow-up Questions:**
1. What is the difference between `type()` and `isinstance()`?
2. How does Python handle integer overflow?
3. What is the difference between `bytes` and `bytearray`?

**⚠️ Common Mistakes:**
- Forgetting `NoneType` as a data type
- Not knowing that `bool` is a subclass of `int` in Python (`True == 1`, `False == 0`)

**🧠 Edge Cases / Pitfalls:**
- `isinstance(True, int)` returns `True` because `bool` inherits from `int`
- Python integers have arbitrary precision — no overflow like in C/Java
- `0.1 + 0.2 != 0.3` due to floating-point representation

---

### Q5. List vs Tuple 🟢

**Definition:**
- **List**: Mutable, ordered collection of items enclosed in `[]`
- **Tuple**: Immutable, ordered collection of items enclosed in `()`

**Why it matters:**
Choosing between list and tuple affects performance, memory usage, and data integrity.

**Comparison Table:**

| Feature | List | Tuple |
|---------|------|-------|
| **Syntax** | `[1, 2, 3]` | `(1, 2, 3)` |
| **Mutable** | Yes | No |
| **Speed** | Slower | Faster |
| **Memory** | More | Less |
| **Methods** | Many (append, remove, etc.) | Few (count, index) |
| **Use Case** | Dynamic data | Fixed data, dict keys |

**Code Examples:**
```python
# List - Mutable
my_list = [1, 2, 3]
my_list[0] = 10         # OK
my_list.append(4)       # OK
my_list.remove(2)       # OK
print(my_list)          # [10, 3, 4]

# Tuple - Immutable
my_tuple = (1, 2, 3)
# my_tuple[0] = 10      # TypeError: tuple object doesn't support item assignment
# my_tuple.append(4)    # AttributeError: no append method

# Tuple with one element (note the comma!)
single = (1,)           # Tuple
not_tuple = (1)         # This is just int 1

# Tuple unpacking
coordinates = (10, 20)
x, y = coordinates      # x=10, y=20

# Tuple as dictionary key (immutable required)
locations = {
    (0, 0): "origin",
    (1, 1): "point A"
}
```

**Performance Comparison:**
```python
import sys

list_data = [1, 2, 3, 4, 5]
tuple_data = (1, 2, 3, 4, 5)

print(sys.getsizeof(list_data))   # 104 bytes
print(sys.getsizeof(tuple_data))  # 88 bytes

# Tuples are more memory efficient
```

**When to Use:**
```python
# Use List when:
# - Data changes frequently
# - Need to add/remove elements
shopping_cart = ["apple", "banana"]
shopping_cart.append("orange")

# Use Tuple when:
# - Data should not change
# - Dictionary keys
# - Function returns multiple values
def get_coordinates():
    return (10, 20)  # Immutable return

coordinates = {(0, 0): "home", (1, 1): "work"}  # Valid
# coordinates = {[0, 0]: "home"}  # Error: list not hashable
```

**Key Takeaway:**
Use lists for dynamic data that changes; use tuples for fixed data that shouldn't change - tuples are faster and use less memory.

**⚡ Interviewer Expects:**
- Clear mutability distinction with examples
- Performance/memory difference (tuples are faster and smaller)
- When to use each: tuples as dict keys, function return values, named constants

**🔍 Follow-up Questions:**
1. Can a tuple contain mutable objects? What happens if you modify them?
2. How do you create a single-element tuple?
3. What is tuple packing and unpacking?

**⚠️ Common Mistakes:**
- Forgetting the trailing comma for single-element tuples: `(1,)` not `(1)`
- Thinking tuples are "read-only lists" — they serve different semantic purposes
- Not knowing that tuples with mutable elements are NOT hashable

**🧠 Edge Cases / Pitfalls:**
- `t = ([1, 2], [3, 4])` — the tuple is immutable but its list elements can be modified
- `hash(([1, 2],))` raises `TypeError` — tuple with mutable element is unhashable
- Tuple unpacking works with any iterable: `a, b, c = "xyz"`

---

### Q6. Dictionary and Set 🟢

**Definition:**
- **Dictionary**: Ordered (Python 3.7+) collection of key-value pairs (mutable)
- **Set**: Unordered collection of unique elements (mutable)

**Dictionary Operations:**
```python
# Creating dictionaries
student = {"name": "Alice", "age": 20, "grade": "A"}
empty_dict = {}
dict_constructor = dict(name="Bob", age=22)

# Accessing values
print(student["name"])          # Alice
print(student.get("age"))       # 20
print(student.get("missing", "N/A"))  # N/A (default value)

# Adding/Updating
student["major"] = "CS"         # Add new key
student["age"] = 21             # Update existing

# Removing
del student["grade"]            # Remove key
popped = student.pop("major")   # Remove and return value
student.clear()                 # Remove all items

# Iteration
person = {"name": "John", "age": 30, "city": "NYC"}
for key in person:
    print(key, person[key])

for key, value in person.items():
    print(f"{key}: {value}")

# Dictionary comprehension
squares = {x: x**2 for x in range(1, 6)}
# {1: 1, 2: 4, 3: 9, 4: 16, 5: 25}

# Useful methods
print(person.keys())            # dict_keys(['name', 'age', 'city'])
print(person.values())          # dict_values(['John', 30, 'NYC'])
print(person.items())           # dict_items([('name', 'John'), ...])
```

**Set Operations:**
```python
# Creating sets
numbers = {1, 2, 3, 4, 5}
empty_set = set()  # Note: {} creates empty dict, not set!
from_list = set([1, 2, 2, 3])  # {1, 2, 3} - duplicates removed

# Adding/Removing
numbers.add(6)                  # Add element
numbers.remove(3)               # Remove (raises KeyError if not found)
numbers.discard(10)             # Remove (no error if not found)
popped = numbers.pop()          # Remove and return arbitrary element

# Set operations
set1 = {1, 2, 3, 4}
set2 = {3, 4, 5, 6}

union = set1 | set2             # {1, 2, 3, 4, 5, 6}
intersection = set1 & set2      # {3, 4}
difference = set1 - set2        # {1, 2}
symmetric_diff = set1 ^ set2    # {1, 2, 5, 6}

# Methods
print(set1.union(set2))
print(set1.intersection(set2))
print(set1.issubset(set2))      # False
print(set1.issuperset({1, 2}))  # True

# Set comprehension
even_squares = {x**2 for x in range(10) if x % 2 == 0}
# {0, 4, 16, 36, 64}

# Remove duplicates from list
nums = [1, 2, 2, 3, 3, 3, 4]
unique = list(set(nums))        # [1, 2, 3, 4]
```

**Key Takeaway:**
Dictionaries store key-value pairs with O(1) lookup; Sets store unique elements with fast membership testing and set operations.

**⚡ Interviewer Expects:**
- Explain that dicts are ordered since Python 3.7 (insertion order preserved)
- Know O(1) average-case complexity for dict/set operations
- Understand hashing — why keys must be hashable

**🔍 Follow-up Questions:**
1. How does Python implement dictionaries internally (hash tables)?
2. What makes an object hashable? Can you use a list as a dict key?
3. What is the difference between `dict.get()` and `dict[]` access?

**⚠️ Common Mistakes:**
- Creating empty set with `{}` — this creates an empty dict, not a set! Use `set()`
- Using mutable objects (lists) as dictionary keys — raises `TypeError`
- Forgetting that `dict.keys()`, `dict.values()`, `dict.items()` return view objects, not lists

**🧠 Edge Cases / Pitfalls:**
- `{True: 'yes', 1: 'no'}` — `True == 1` so this dict has only ONE key: `{True: 'no'}`
- Set operations like `|`, `&`, `-` work on sets but not dicts (use `dict.update()`)
- `dict.pop()` with no default raises `KeyError`; `dict.get()` returns `None`

---

### Q7. Mutable vs Immutable 🟢

**Definition:**
- **Mutable**: Objects that can be changed after creation (list, dict, set)
- **Immutable**: Objects that cannot be changed after creation (int, str, tuple)

**Why it matters:**
Understanding mutability prevents bugs related to unexpected data changes and helps in choosing appropriate data structures.

**Mutable Objects:**
```python
# List - Mutable
my_list = [1, 2, 3]
my_list[0] = 10         # Modifies original
my_list.append(4)       # Modifies original
print(my_list)          # [10, 2, 3, 4]

# Dictionary - Mutable
my_dict = {"a": 1}
my_dict["b"] = 2        # Modifies original
print(my_dict)          # {"a": 1, "b": 2}

# Set - Mutable
my_set = {1, 2, 3}
my_set.add(4)           # Modifies original
print(my_set)           # {1, 2, 3, 4}
```

**Immutable Objects:**
```python
# String - Immutable
text = "hello"
# text[0] = "H"         # TypeError: str object doesn't support item assignment
new_text = text.upper()  # Creates new string, doesn't modify original
print(text)              # "hello" (unchanged)
print(new_text)          # "HELLO"

# Tuple - Immutable
coords = (10, 20)
# coords[0] = 15        # TypeError

# Integer - Immutable
x = 10
x = x + 1               # Creates new int object, doesn't modify 10
```

**Important Gotcha - Mutable Default Arguments:**
```python
# BAD: Mutable default argument
def add_item_bad(item, lst=[]):
    lst.append(item)
    return lst

print(add_item_bad(1))  # [1]
print(add_item_bad(2))  # [1, 2] - Unexpected! Same list used

# GOOD: Use None as default
def add_item_good(item, lst=None):
    if lst is None:
        lst = []
    lst.append(item)
    return lst

print(add_item_good(1))  # [1]
print(add_item_good(2))  # [2] - Expected! New list each time
```

**Reference vs Copy:**
```python
# Mutable - Reference
list1 = [1, 2, 3]
list2 = list1           # Reference, not copy
list2[0] = 10
print(list1)            # [10, 2, 3] - Original changed!

# To copy: use .copy() or list()
list3 = list1.copy()
list3[0] = 99
print(list1)            # [10, 2, 3] - Original unchanged

# Immutable - Always creates new object
a = 10
b = a
b = 20
print(a)                # 10 - Original unchanged
```

**Key Takeaway:**
Mutable objects can be changed in-place; immutable objects create new objects on modification. Beware of mutable default arguments!

**⚡ Interviewer Expects:**
- Clear examples of mutable vs immutable types
- The mutable default argument gotcha (very commonly asked!)
- Explain WHY immutability matters: thread safety, hashability, predictability

**🔍 Follow-up Questions:**
1. Why are strings immutable in Python?
2. What is the mutable default argument problem and how do you fix it?
3. How does immutability relate to hashability?

**⚠️ Common Mistakes:**
- The classic `def func(lst=[])` bug — the list is created ONCE at function definition
- Thinking `x = x + 1` modifies the integer — it creates a new int object
- Forgetting that `frozenset` is the immutable version of `set`

**🧠 Edge Cases / Pitfalls:**
- `a = (1, [2, 3])` — tuple is immutable but `a[1].append(4)` works! The tuple reference is fixed, not the list content
- String "modification" methods like `.upper()` always return NEW strings
- `id()` can be reused after an object is garbage collected

---



### Q8. Pass by Reference or Value? 🟢

**Definition:**
Python uses "pass by object reference" (or "pass by assignment"). The behavior depends on whether the object is mutable or immutable.

**Why it matters:**
Understanding this prevents bugs related to unexpected function side effects and data modification.

**How it works:**
```python
# Immutable objects (int, str, tuple) - appears like pass by value
def modify_immutable(x):
    x = 100  # Creates new object, doesn't affect original
    print(f"Inside function: {x}")

num = 10
modify_immutable(num)
print(f"Outside function: {num}")  # Still 10

# Mutable objects (list, dict) - appears like pass by reference
def modify_mutable(lst):
    lst.append(4)  # Modifies original list
    print(f"Inside function: {lst}")

my_list = [1, 2, 3]
modify_mutable(my_list)
print(f"Outside function: {my_list}")  # [1, 2, 3, 4] - Modified!

# Reassignment doesn't affect original (even for mutable)
def reassign_list(lst):
    lst = [99, 99]  # Creates new object, doesn't affect original
    print(f"Inside function after reassignment: {lst}")

my_list = [1, 2, 3]
reassign_list(my_list)
print(f"Outside after reassignment: {my_list}")  # [1, 2, 3] - Unchanged
```

**Key Takeaway:**
Python passes object references. Modifying mutable objects affects the original; reassignment creates a new object.

**⚡ Interviewer Expects:**
- Explain "pass by object reference" (also called "pass by assignment")
- Demonstrate with both mutable and immutable examples
- Distinguish between mutation (modifying in-place) and rebinding (reassignment)

**🔍 Follow-up Questions:**
1. What happens when you pass a list to a function and reassign it inside?
2. How is Python's passing mechanism different from C's pass-by-value and pass-by-reference?
3. How do you prevent a function from modifying a list you pass to it?

**⚠️ Common Mistakes:**
- Saying Python is "pass by value" or "pass by reference" — it's neither; it's "pass by object reference"
- Confusing mutation (`lst.append(x)`) with rebinding (`lst = new_list`)

**🧠 Edge Cases / Pitfalls:**
- `def f(x): x += 1` — for integers, `x` is rebound locally; for lists, `+=` calls `__iadd__` which mutates in-place!
- `list += [1]` mutates the list (calls `extend`), but `list = list + [1]` creates a new list

---

**Definition:**
- `*args`: Allows a function to accept any number of positional arguments (collected as a tuple)
- `**kwargs`: Allows a function to accept any number of keyword arguments (collected as a dict)

**Why it matters:**
Essential for writing flexible, reusable functions that can handle variable numbers of arguments — used extensively in decorators, wrappers, and APIs.

**Code Example:**
```python
# *args - variable positional arguments
def sum_all(*args):
    print(type(args))  # <class 'tuple'>
    return sum(args)

print(sum_all(1, 2, 3))        # 6
print(sum_all(1, 2, 3, 4, 5))  # 15

# **kwargs - variable keyword arguments
def print_info(**kwargs):
    print(type(kwargs))  # <class 'dict'>
    for key, value in kwargs.items():
        print(f"{key}: {value}")

print_info(name="Alice", age=25, city="NYC")

# Combining both
def mixed(required, *args, **kwargs):
    print(f"Required: {required}")
    print(f"Args: {args}")
    print(f"Kwargs: {kwargs}")

mixed("hello", 1, 2, 3, name="Alice", age=25)

# Unpacking with * and **
def add(a, b, c):
    return a + b + c

nums = [1, 2, 3]
print(add(*nums))  # Unpack list as positional args

info = {'a': 1, 'b': 2, 'c': 3}
print(add(**info))  # Unpack dict as keyword args

# Practical: Decorator using *args/**kwargs
from functools import wraps

def logger(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        print(f"Calling {func.__name__} with args={args}, kwargs={kwargs}")
        result = func(*args, **kwargs)
        print(f"Returned: {result}")
        return result
    return wrapper

@logger
def multiply(x, y):
    return x * y

multiply(3, 4)

# Order matters: regular, *args, keyword-only, **kwargs
def full_example(pos1, pos2, *args, kw_only=None, **kwargs):
    pass
```

**Key Takeaway:**
`*args` collects extra positional args as tuple; `**kwargs` collects extra keyword args as dict. Order: positional → `*args` → keyword-only → `**kwargs`.

**⚡ Interviewer Expects:**
- Explain the difference between `*args` (tuple) and `**kwargs` (dict)
- Show correct ordering in function signatures
- Demonstrate unpacking with `*` and `**` when calling functions

**🔍 Follow-up Questions:**
1. What is the correct order of parameters: positional, `*args`, keyword-only, `**kwargs`?
2. How do you use `*args` and `**kwargs` in a decorator?
3. What is the difference between `*args` in a function definition vs a function call?

**⚠️ Common Mistakes:**
- Wrong parameter order: `def f(**kwargs, *args)` — `**kwargs` must come last
- Forgetting that `*args` is a tuple, not a list — you can't append to it
- Confusing `*args` in definition (collects) vs `*args` in call (unpacks)

**🧠 Edge Cases / Pitfalls:**
- `def f(*args, keyword_only)` — `keyword_only` MUST be passed as keyword argument
- You can name them anything: `*numbers`, `**options` — `args`/`kwargs` are just conventions
- `f(**{'a': 1, 'b': 2})` is equivalent to `f(a=1, b=2)`

---

### Q10. Lambda Functions 🟢

**Definition:**
Lambda functions are anonymous, single-expression functions defined with the `lambda` keyword. They can take any number of arguments but contain only one expression.

**Why it matters:**
Useful for short, throwaway functions — especially as arguments to `map()`, `filter()`, `sorted()`, and other higher-order functions.

**Code Example:**
```python
# Basic lambda
square = lambda x: x ** 2
print(square(5))  # 25

# Multiple arguments
add = lambda x, y: x + y
print(add(3, 4))  # 7

# Lambda with default argument
greet = lambda name, greeting="Hello": f"{greeting}, {name}!"
print(greet("Alice"))         # Hello, Alice!
print(greet("Bob", "Hi"))     # Hi, Bob!

# Lambda in sorted()
students = [
    {"name": "Alice", "grade": 85},
    {"name": "Bob", "grade": 92},
    {"name": "Charlie", "grade": 78}
]
sorted_students = sorted(students, key=lambda s: s["grade"], reverse=True)
print([s["name"] for s in sorted_students])  # ['Bob', 'Alice', 'Charlie']

# Lambda in map()
numbers = [1, 2, 3, 4, 5]
squared = list(map(lambda x: x**2, numbers))
print(squared)  # [1, 4, 9, 16, 25]

# Lambda in filter()
evens = list(filter(lambda x: x % 2 == 0, numbers))
print(evens)  # [2, 4]

# Conditional expression in lambda
classify = lambda x: "positive" if x > 0 else ("negative" if x < 0 else "zero")
print(classify(5))   # positive
print(classify(-3))  # negative
print(classify(0))   # zero

# Lambda vs regular function
# Lambda: for simple, one-off use
double = lambda x: x * 2

# Regular function: for complex logic, reuse, documentation
def double_func(x):
    """Doubles the input value."""
    return x * 2
```

**Key Takeaway:**
Lambdas are anonymous single-expression functions. Use them for short callbacks in `sorted()`, `map()`, `filter()`. For complex logic, prefer named functions.

**⚡ Interviewer Expects:**
- Explain syntax and limitations (single expression only)
- Show practical use with `sorted()`, `map()`, `filter()`
- Know when NOT to use lambda (complex logic, reuse, documentation)

**🔍 Follow-up Questions:**
1. What are the limitations of lambda functions compared to regular functions?
2. Can a lambda function have multiple statements?
3. When would you prefer a named function over a lambda?

**⚠️ Common Mistakes:**
- Using lambda for complex logic that needs multiple lines — use `def` instead
- Assigning lambda to a variable and reusing it — defeats the purpose; use `def`
- Forgetting that lambda can't contain statements (only expressions)

**🧠 Edge Cases / Pitfalls:**
- Lambda in a loop closure: `funcs = [lambda: i for i in range(3)]` — all return 2! Use `lambda i=i: i` to capture
- `lambda x: x if x > 0 else -x` is valid (ternary expression), but `lambda x: if x > 0: ...` is not
- PEP 8 discourages assigning lambdas to variables: use `def` instead

---

### Q11. List Comprehension 🟢

**Definition:**
A concise, Pythonic way to create lists using a single line of code. Syntax: `[expression for item in iterable if condition]`

**Why it matters:**
More readable and faster than equivalent `for` loops. A hallmark of Pythonic code that interviewers specifically look for.

**Code Example:**
```python
# Basic list comprehension
squares = [x**2 for x in range(10)]
print(squares)  # [0, 1, 4, 9, 16, 25, 36, 49, 64, 81]

# With condition (filter)
evens = [x for x in range(20) if x % 2 == 0]
print(evens)  # [0, 2, 4, 6, 8, 10, 12, 14, 16, 18]

# Transformation + filter
even_squares = [x**2 for x in range(10) if x % 2 == 0]
print(even_squares)  # [0, 4, 16, 36, 64]

# Nested list comprehension (flatten 2D list)
matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
flat = [num for row in matrix for num in row]
print(flat)  # [1, 2, 3, 4, 5, 6, 7, 8, 9]

# Nested comprehension (create 2D list)
grid = [[i * j for j in range(1, 4)] for i in range(1, 4)]
print(grid)  # [[1, 2, 3], [2, 4, 6], [3, 6, 9]]

# String processing
words = ["hello", "world", "python"]
upper_words = [w.upper() for w in words]
print(upper_words)  # ['HELLO', 'WORLD', 'PYTHON']

# Conditional expression (if-else in expression)
labels = ["even" if x % 2 == 0 else "odd" for x in range(6)]
print(labels)  # ['even', 'odd', 'even', 'odd', 'even', 'odd']

# Dictionary comprehension
word_lengths = {word: len(word) for word in words}
print(word_lengths)  # {'hello': 5, 'world': 5, 'python': 6}

# Set comprehension
unique_lengths = {len(word) for word in words}
print(unique_lengths)  # {5, 6}

# Generator expression (memory efficient)
gen = (x**2 for x in range(1000000))  # No memory allocated yet
print(next(gen))  # 0

# Performance comparison
import timeit
loop_time = timeit.timeit('[x**2 for x in range(1000)]', number=10000)
print(f"List comprehension: {loop_time:.4f}s")
```

**Key Takeaway:**
List comprehensions are faster and more readable than loops. Syntax: `[expr for item in iterable if cond]`. Use generator expressions `()` for memory efficiency.

**⚡ Interviewer Expects:**
- Show the syntax clearly with filtering and transformation
- Explain why it's faster than a for loop (optimized C implementation)
- Know when to use generator expression `()` vs list comprehension `[]`

**🔍 Follow-up Questions:**
1. What is the difference between a list comprehension and a generator expression?
2. How do you write a nested list comprehension to flatten a 2D list?
3. When would you NOT use a list comprehension?

**⚠️ Common Mistakes:**
- Nesting too deeply — more than 2 levels becomes unreadable; use regular loops
- Using list comprehension when a generator expression would suffice (memory waste)
- Putting the `if-else` in the wrong place: `[x if cond else y for x in lst]` vs `[x for x in lst if cond]`

**🧠 Edge Cases / Pitfalls:**
- `[x for x in range(5) if x > 2 else 0]` — SYNTAX ERROR! `if-else` must be in expression part
- Variables in list comprehensions have their own scope in Python 3 (unlike Python 2)
- `[[0]*3]*3` creates 3 references to the SAME inner list — use `[[0]*3 for _ in range(3)]`

---

### Q12. Map, Filter, Reduce 🟢

**Definition:**
Functional programming tools for transforming and aggregating iterables:
- `map()`: Apply function to every element
- `filter()`: Keep elements where function returns True
- `reduce()`: Accumulate elements into single value (from `functools`)

**Why it matters:**
Core functional programming concepts. Understanding them shows knowledge of higher-order functions and lazy evaluation.

**Code Example:**
```python
from functools import reduce

numbers = [1, 2, 3, 4, 5]

# map() - Transform each element
squared = list(map(lambda x: x**2, numbers))
print(squared)  # [1, 4, 9, 16, 25]

# map() with named function
def double(x):
    return x * 2

doubled = list(map(double, numbers))
print(doubled)  # [2, 4, 6, 8, 10]

# map() with multiple iterables
a = [1, 2, 3]
b = [10, 20, 30]
sums = list(map(lambda x, y: x + y, a, b))
print(sums)  # [11, 22, 33]

# filter() - Keep elements matching condition
evens = list(filter(lambda x: x % 2 == 0, numbers))
print(evens)  # [2, 4]

# filter() with None removes falsy values
mixed = [0, 1, "", "hello", None, True, False]
truthy = list(filter(None, mixed))
print(truthy)  # [1, 'hello', True]

# reduce() - Accumulate to single value
total = reduce(lambda x, y: x + y, numbers)
print(total)  # 15

product = reduce(lambda x, y: x * y, numbers)
print(product)  # 120

# reduce() with initial value
total_with_start = reduce(lambda x, y: x + y, numbers, 100)
print(total_with_start)  # 115

# Modern Pythonic alternatives (often preferred)
# map() → list comprehension
squared_lc = [x**2 for x in numbers]

# filter() → list comprehension with condition
evens_lc = [x for x in numbers if x % 2 == 0]

# reduce() → sum(), max(), min() for common cases
total_builtin = sum(numbers)
maximum = max(numbers)

# When to use map/filter vs comprehensions
# map/filter: when using existing named functions
import math
roots = list(map(math.sqrt, numbers))  # Cleaner than [math.sqrt(x) for x in numbers]

# Chaining
result = list(map(lambda x: x**2, filter(lambda x: x % 2 == 0, numbers)))
print(result)  # [4, 16]
```

**Key Takeaway:**
`map()` transforms, `filter()` selects, `reduce()` accumulates. All return lazy iterators. List comprehensions are often more Pythonic, but `map`/`filter` shine with existing named functions.

**⚡ Interviewer Expects:**
- Explain all three with examples
- Know that `map()` and `filter()` return iterators (lazy), not lists
- Compare with list comprehensions and know when each is preferred

**🔍 Follow-up Questions:**
1. What does `filter(None, iterable)` do?
2. How would you implement `reduce()` manually?
3. Why was `reduce()` moved to `functools` in Python 3?

**⚠️ Common Mistakes:**
- Forgetting to wrap `map()`/`filter()` in `list()` to get a list
- Using `map()` with a lambda when a list comprehension would be cleaner
- Not knowing `reduce()` is in `functools`, not a built-in in Python 3

**🧠 Edge Cases / Pitfalls:**
- `map()` with multiple iterables stops at the shortest one (like `zip()`)
- `filter(None, [0, 1, False, True, "", "hello"])` → `[1, True, "hello"]` — removes ALL falsy values
- `reduce()` on empty sequence raises `TypeError` unless initial value is provided

---

### Q13. Modules and Packages 🟢

**Definition:**
- **Module**: A Python file (.py) containing code (functions, classes, variables)
- **Package**: A directory containing multiple modules with an `__init__.py` file

**Why it matters:**
Modules and packages enable code organization, reusability, and namespace management in large projects.

**Module Usage:**
```python
# my_module.py
def greet(name):
    return f"Hello, {name}!"

PI = 3.14159

class Calculator:
    def add(self, a, b):
        return a + b

# main.py
import my_module
print(my_module.greet("Alice"))
print(my_module.PI)

# Or specific imports
from my_module import greet, PI
print(greet("Bob"))

# Import with alias
import my_module as mm
print(mm.greet("Charlie"))
```

**Package Structure:**
```python
# Directory structure:
# mypackage/
#     __init__.py
#     module1.py
#     module2.py
#     subpackage/
#         __init__.py
#         module3.py

# Usage
import mypackage.module1
from mypackage.subpackage import module3
from mypackage import *  # imports what's in __init__.py

# __init__.py can initialize package
# mypackage/__init__.py
__all__ = ['module1', 'module2']
from .module1 import func1
```

**Built-in Modules:**
```python
import os  # Operating system interface
import sys  # System-specific parameters
import math  # Mathematical functions
import datetime  # Date and time
import json  # JSON encoder/decoder
import re  # Regular expressions
import random  # Random number generation

# Check module location
print(os.__file__)

# List module contents
print(dir(math))
```

**Key Takeaway:**
Modules are single Python files; packages are directories with `__init__.py`. Use imports to organize and reuse code.

**⚡ Interviewer Expects:**
- Distinguish module vs package vs library
- Explain `__init__.py` and its role
- Know relative vs absolute imports

**🔍 Follow-up Questions:**
1. What is the difference between `import module` and `from module import func`?
2. What does `if __name__ == '__main__':` do?
3. What is the difference between relative and absolute imports?

**⚠️ Common Mistakes:**
- Naming your file the same as a standard library module (e.g., `random.py`) — shadows the built-in
- Using `from module import *` in production — pollutes namespace and makes code hard to read
- Not understanding that `import` caches modules in `sys.modules`

**🧠 Edge Cases / Pitfalls:**
- `__name__ == '__main__'` is False when the module is imported, True when run directly
- Circular imports cause `ImportError` or partially initialized modules
- `sys.modules` caching means re-importing doesn't re-execute module code

---

**Definition:**
Exception handling allows programs to respond to runtime errors gracefully using `try`, `except`, `else`, `finally`, and `raise`.

**Why it matters:**
Robust programs must handle errors without crashing. Exception handling separates normal logic from error-handling logic.

**Code Example:**
```python
# Basic try-except
try:
    result = 10 / 0
except ZeroDivisionError:
    print("Cannot divide by zero!")

# Multiple except clauses
def safe_convert(value):
    try:
        return int(value)
    except ValueError:
        print(f"Cannot convert '{value}' to int")
        return None
    except TypeError:
        print(f"Wrong type: {type(value)}")
        return None

# Catching multiple exceptions in one clause
try:
    x = int("abc")
except (ValueError, TypeError) as e:
    print(f"Conversion error: {e}")

# else clause (runs if no exception)
try:
    result = 10 / 2
except ZeroDivisionError:
    print("Error!")
else:
    print(f"Success: {result}")  # Runs here

# finally clause (always runs)
def read_file(filename):
    f = None
    try:
        f = open(filename, 'r')
        return f.read()
    except FileNotFoundError:
        print(f"File {filename} not found")
        return None
    finally:
        if f:
            f.close()  # Always closes file

# Raising exceptions
def validate_age(age):
    if not isinstance(age, int):
        raise TypeError(f"Age must be int, got {type(age)}")
    if age < 0 or age > 150:
        raise ValueError(f"Age {age} is out of valid range")
    return age

# Re-raising exceptions
try:
    validate_age(-5)
except ValueError as e:
    print(f"Caught: {e}")
    raise  # Re-raise the same exception

# Custom exceptions
class InsufficientFundsError(Exception):
    def __init__(self, amount, balance):
        self.amount = amount
        self.balance = balance
        super().__init__(f"Cannot withdraw {amount}. Balance: {balance}")

class BankAccount:
    def __init__(self, balance):
        self.balance = balance
    
    def withdraw(self, amount):
        if amount > self.balance:
            raise InsufficientFundsError(amount, self.balance)
        self.balance -= amount
        return self.balance

account = BankAccount(100)
try:
    account.withdraw(200)
except InsufficientFundsError as e:
    print(e)  # Cannot withdraw 200. Balance: 100

# Exception hierarchy
# BaseException
#   SystemExit, KeyboardInterrupt, GeneratorExit
#   Exception
#     ValueError, TypeError, KeyError, IndexError, etc.

# Catching base class catches all subclasses
try:
    x = int("abc")
except Exception as e:
    print(f"Any exception: {type(e).__name__}: {e}")
```

**Key Takeaway:**
Use `try/except/else/finally` for error handling. Create custom exceptions for domain-specific errors. Never use bare `except:` — always specify exception type.

**⚡ Interviewer Expects:**
- Explain all four clauses: `try`, `except`, `else`, `finally`
- Know when to use `else` (runs only if no exception) vs `finally` (always runs)
- Demonstrate custom exception creation

**🔍 Follow-up Questions:**
1. What is the difference between `except Exception` and bare `except:`?
2. When does the `else` clause in a try block execute?
3. Can `finally` block suppress exceptions?

**⚠️ Common Mistakes:**
- Using bare `except:` — catches `SystemExit`, `KeyboardInterrupt`, and other non-error exceptions
- Catching too broad an exception (`except Exception`) and hiding real bugs
- Not re-raising exceptions when you can't handle them properly

**🧠 Edge Cases / Pitfalls:**
- `finally` runs even if there's a `return` in `try` or `except` — can override the return value!
- `except (TypeError, ValueError) as e:` — both exceptions share the same handler
- Exception chaining: `raise NewError() from original_error` preserves the original traceback

---

### Q15. File Operations 🟢

**Definition:**
Python provides built-in functions and context managers for reading, writing, and manipulating files.

**Why it matters:**
File handling is essential for data processing, logging, configuration management, and persistence.

**File Modes:**
- `'r'`: Read (default)
- `'w'`: Write (overwrites)
- `'a'`: Append
- `'r+'`: Read and write
- `'b'`: Binary mode
- `'t'`: Text mode (default)

**Reading Files:**
```python
# Method 1: with statement (recommended)
with open('file.txt', 'r') as f:
    content = f.read()  # Read entire file
    print(content)

# Method 2: read line by line
with open('file.txt', 'r') as f:
    for line in f:
        print(line.strip())

# Method 3: readlines (all lines as list)
with open('file.txt', 'r') as f:
    lines = f.readlines()
    print(lines)

# Method 4: read specific number of characters
with open('file.txt', 'r') as f:
    chunk = f.read(100)  # Read first 100 chars
```

**Writing Files:**
```python
# Write mode (overwrites)
with open('output.txt', 'w') as f:
    f.write("Hello, World!\n")
    f.write("Python is awesome!")

# Append mode
with open('output.txt', 'a') as f:
    f.write("\nAppending new line")

# Write multiple lines
lines = ['Line 1\n', 'Line 2\n', 'Line 3\n']
with open('output.txt', 'w') as f:
    f.writelines(lines)
```

**File Operations:**
```python
import os

# Check if file exists
if os.path.exists('file.txt'):
    print("File exists")

# Get file size
size = os.path.getsize('file.txt')
print(f"Size: {size} bytes")

# Rename file
os.rename('old_name.txt', 'new_name.txt')

# Delete file
os.remove('file.txt')

# Get current directory
print(os.getcwd())

# List directory contents
print(os.listdir('.'))
```

**Binary Files:**
```python
# Write binary
with open('data.bin', 'wb') as f:
    f.write(b'\x00\x01\x02\x03')

# Read binary
with open('data.bin', 'rb') as f:
    data = f.read()
    print(data)
```

**Key Takeaway:**
Always use `with` statement for automatic file closing. Know different modes and methods for reading/writing.

**⚡ Interviewer Expects:**
- Explain why `with` is preferred (automatic cleanup even on exceptions)
- Know all file modes and their differences
- Understand encoding parameter for text files

**🔍 Follow-up Questions:**
1. What happens if you don't close a file in Python?
2. What is the difference between `read()`, `readline()`, and `readlines()`?
3. How do you handle file encoding issues?

**⚠️ Common Mistakes:**
- Not using `with` statement — file may not be closed if exception occurs
- Opening in `'w'` mode when you meant `'a'` — overwrites the entire file!
- Forgetting to specify encoding: `open('file.txt', 'r', encoding='utf-8')`

**🧠 Edge Cases / Pitfalls:**
- `f.read()` on a large file loads everything into memory — use iteration or `readline()` for large files
- `'r+'` mode requires the file to exist; `'w+'` creates or truncates
- On Windows, text mode converts `\n` to `\r\n` — use `'rb'`/`'wb'` for binary consistency

---

**Definition:**
- `==`: Equality operator — checks if two objects have the **same value**
- `is`: Identity operator — checks if two objects are the **same object in memory** (same `id()`)

**Why it matters:**
Confusing `is` and `==` is a very common bug. They behave differently for mutable objects and small integers/strings due to Python's interning.

**Code Example:**
```python
# == checks value equality
a = [1, 2, 3]
b = [1, 2, 3]
print(a == b)   # True  (same values)
print(a is b)   # False (different objects in memory)
print(id(a), id(b))  # Different ids

# is checks identity
c = a           # c points to same object as a
print(a is c)   # True  (same object)
print(a == c)   # True  (same values too)

# Integer interning (-5 to 256 are cached)
x = 256
y = 256
print(x is y)   # True  (cached/interned)

x = 257
y = 257
print(x is y)   # False (not cached — implementation detail!)
print(x == y)   # True  (same value)

# String interning
s1 = "hello"
s2 = "hello"
print(s1 is s2)  # True  (interned — short strings without spaces)

s1 = "hello world"
s2 = "hello world"
print(s1 is s2)  # May be True or False (implementation-dependent)
print(s1 == s2)  # Always True

# Correct use of 'is': comparing with None, True, False
value = None
if value is None:       # Correct
    print("No value")

if value == None:       # Works but not Pythonic
    print("No value")

# Never use 'is' for value comparison
num = 1000
if num is 1000:         # Wrong! May fail for large numbers
    pass
if num == 1000:         # Correct
    pass

# Practical example
def process(data=None):
    if data is None:    # Correct way to check for None
        data = []
    return data
```

**Key Takeaway:**
Use `==` for value comparison. Use `is` only for `None`, `True`, `False` checks. Never use `is` to compare integers, strings, or other values.

**⚡ Interviewer Expects:**
- Clear distinction: `==` checks value, `is` checks identity (same memory address)
- Explain integer interning (-5 to 256) and string interning
- Know the correct use: `if x is None:` not `if x == None:`

**🔍 Follow-up Questions:**
1. Why does `is` work for small integers but not large ones?
2. What is string interning and when does Python do it automatically?
3. How do you check if two variables point to the same object?

**⚠️ Common Mistakes:**
- Using `is` to compare integers: `if count is 0:` — works for small ints but fails for large ones
- Using `== None` instead of `is None` — works but not Pythonic (PEP 8 violation)
- Assuming string interning is guaranteed — it's an implementation detail

**🧠 Edge Cases / Pitfalls:**
- `[] == []` is `True` but `[] is []` is `False` — two different empty list objects
- `None is None` is always `True` — there's only one `None` object
- `sys.intern()` can force string interning for performance optimization

---

**Definition:**
- **Module**: A Python file (.py) containing code (functions, classes, variables)
- **Package**: A directory containing multiple modules with an `__init__.py` file

**Why it matters:**
Modules and packages enable code organization, reusability, and namespace management in large projects.

**Module Usage:**
```python
# my_module.py
def greet(name):
    return f"Hello, {name}!"

PI = 3.14159

class Calculator:
    def add(self, a, b):
        return a + b

# main.py
import my_module
print(my_module.greet("Alice"))
print(my_module.PI)

# Or specific imports
from my_module import greet, PI
print(greet("Bob"))

# Import with alias
import my_module as mm
print(mm.greet("Charlie"))
```

**Package Structure:**
```python
# Directory structure:
# mypackage/
#     __init__.py
#     module1.py
#     module2.py
#     subpackage/
#         __init__.py
#         module3.py

# Usage
import mypackage.module1
from mypackage.subpackage import module3
from mypackage import *  # imports what's in __init__.py

# __init__.py can initialize package
# mypackage/__init__.py
__all__ = ['module1', 'module2']
from .module1 import func1
```

**Built-in Modules:**
```python
import os  # Operating system interface
import sys  # System-specific parameters
import math  # Mathematical functions
import datetime  # Date and time
import json  # JSON encoder/decoder
import re  # Regular expressions
import random  # Random number generation

# Check module location
print(os.__file__)

# List module contents
print(dir(math))
```

**Key Takeaway:**
Modules are single Python files; packages are directories with `__init__.py`. Use imports to organize and reuse code.

**⚡ Interviewer Expects:**
- Know the import search order: `sys.modules` cache → built-ins → `sys.path` directories.
- Know `__all__` in `__init__.py` controls what `from package import *` exports.
- Know relative imports (`from . import module`) vs absolute imports.

**🔍 Follow-up Questions:**
1. What is the difference between `import module` and `from module import name`?
2. How does Python's import system find modules?
3. What is `__init__.py` and what happens if it's missing?

**⚠️ Common Mistakes:**
- Naming a file the same as a standard library module (e.g., `random.py`) — shadows the built-in.
- Using `from module import *` in production — pollutes namespace and makes dependencies unclear.
- Forgetting that `import` caches modules in `sys.modules` — re-importing doesn't re-execute the module.

**🧠 Edge Cases / Pitfalls:**
- `importlib.reload(module)` re-executes the module — useful for development but risky in production.
- Namespace packages (Python 3.3+): directories without `__init__.py` can still be packages.
- `__name__ == '__main__'` guard: code inside only runs when the file is executed directly, not imported.

---

**Definition:**
- **Local variables**: Defined inside functions, accessible only within that function
- **Global variables**: Defined outside functions, accessible throughout the module

**Why it matters:**
Understanding scope prevents naming conflicts and helps write cleaner, more maintainable code.

**Variable Scope:**
```python
# Global variable
global_var = "I'm global"

def my_function():
    # Local variable
    local_var = "I'm local"
    print(global_var)  # Can access global
    print(local_var)

my_function()
# print(local_var)  # Error: local_var not accessible outside function

# Modifying global variable
count = 0

def increment_wrong():
    count = count + 1  # Error: local variable referenced before assignment

def increment_correct():
    global count  # Declare we're using global variable
    count = count + 1

increment_correct()
print(count)  # 1
```

**LEGB Rule (Scope Resolution Order):**
```python
# L = Local, E = Enclosing, G = Global, B = Built-in

x = "global"

def outer():
    x = "enclosing"
    
    def inner():
        x = "local"
        print(x)  # local
    
    inner()
    print(x)  # enclosing

outer()
print(x)  # global

# Built-in
print(len([1, 2, 3]))  # len is built-in function
```

**nonlocal keyword:**
```python
def outer():
    x = 10
    
    def inner():
        nonlocal x  # Refers to enclosing scope's x
        x = 20
    
    inner()
    print(x)  # 20 - modified by inner()

outer()
```

**Best Practices:**
```python
# AVOID global variables when possible
# BAD
counter = 0

def increment():
    global counter
    counter += 1

# GOOD - use parameters and return values
def increment(counter):
    return counter + 1

counter = 0
counter = increment(counter)
```

**Key Takeaway:**
Use local variables by default. Only use `global` when necessary. Prefer passing parameters and returning values.

**⚡ Interviewer Expects:**
- Explain the LEGB rule (Local → Enclosing → Global → Built-in)
- Demonstrate `global` and `nonlocal` keywords
- Explain why global variables are generally bad practice

**🔍 Follow-up Questions:**
1. What is the LEGB rule and in what order does Python resolve names?
2. What is the difference between `global` and `nonlocal`?
3. Can you shadow a built-in function? What happens?

**⚠️ Common Mistakes:**
- Forgetting `global` keyword when modifying a global variable inside a function
- Using `global` excessively — makes code hard to test and reason about
- Shadowing built-ins: `list = [1, 2, 3]` — now `list()` is broken!

**🧠 Edge Cases / Pitfalls:**
- `UnboundLocalError`: if you assign to a variable anywhere in a function, Python treats it as local throughout — even before the assignment
- `nonlocal` only works for enclosing function scope, not global scope
- Built-in scope is searched last — you can shadow `len`, `print`, etc. (don't!)

---

### Q18. range() Deep Dive & Performance 🟢

**Definition:**
`range()` is a built-in function that returns an immutable sequence of numbers, commonly used for looping a specific number of times in for loops.

**Why it matters:**
Understanding `range()` performance characteristics helps write memory-efficient code and optimize loops.

**Memory Efficiency:**
```python
# range() returns a lazy iterator-like object (not a generator!)
nums = range(1000000)  # Minimal memory (~48 bytes)
print(type(nums))      # <class 'range'>

# Convert to list only when needed
nums_list = list(range(5))  # [0, 1, 2, 3, 4]

# Memory comparison
import sys
print(sys.getsizeof(range(1000000)))       # ~48 bytes
print(sys.getsizeof(list(range(1000000)))) # ~8MB+
```

**Usage Patterns:**
```python
# Basic iteration
for i in range(5):
    print(i)  # 0, 1, 2, 3, 4

# Start, stop, step
for i in range(1, 10, 2):
    print(i)  # 1, 3, 5, 7, 9

# Reverse iteration
for i in range(10, 0, -1):
    print(i)  # 10, 9, 8, ..., 1

# With len() for indexing
my_list = ['a', 'b', 'c']
for i in range(len(my_list)):
    print(i, my_list[i])

# Better: use enumerate()
for i, val in enumerate(my_list):
    print(i, val)
```

**Performance Tips:**
```python
# ✅ GOOD: range() is O(1) for creation
for i in range(1000000):
    pass

# ❌ BAD: Don't convert to list unnecessarily
for i in list(range(1000000)):  # Wastes memory
    pass

# ✅ GOOD: Use range() for fixed iterations
def process_n_times(n):
    for _ in range(n):
        do_something()

# Time complexity: O(n) for iteration, O(1) for access by index
# Space complexity: O(1) - constant memory regardless of range size
```

**Advanced Usage:**
```python
# Chaining ranges (Python 3.3+)
from itertools import chain
for i in chain(range(5), range(10, 15)):
    print(i)  # 0-4, then 10-14

# Range objects support indexing and slicing
r = range(10, 20, 2)  # 10, 12, 14, 16, 18
print(r[2])           # 14
print(r[1:4])         # range(12, 18, 2)

# Membership testing is O(1)
print(14 in r)  # True (calculated, not iterated)
print(15 in r)  # False
```

**Key Takeaway:**
`range()` is memory-efficient (O(1) space) and supports O(1) indexing and membership testing. Never convert to list unless you need mutation or multiple passes.

**⚡ Interviewer Expects:**
- Explain that `range()` is a lazy sequence object (not a generator, not a list)
- Know the memory efficiency: O(1) regardless of size
- Understand O(1) membership testing: `1000 in range(10000)` is instant

**🔍 Follow-up Questions:**
1. What is the difference between `range()` in Python 2 vs Python 3?
2. How does `range()` support O(1) membership testing?
3. Can you slice a `range` object?

**⚠️ Common Mistakes:**
- Converting `range()` to a list unnecessarily: `list(range(1000000))` wastes 8MB
- Using `range(len(lst))` when `enumerate(lst)` is more Pythonic
- Forgetting that `range(stop)` starts at 0, not 1

**🧠 Edge Cases / Pitfalls:**
- `range(5, 0)` produces an empty range (not an error) — need `range(5, 0, -1)` for countdown
- `range` objects support `len()`, indexing, slicing, and `in` operator — all O(1)
- In Python 2, `range()` returned a list; `xrange()` was the lazy version — Python 3 merged them

---

### Q19. String Methods 🟢

**Definition:**
Python strings have numerous built-in methods for manipulation, searching, and formatting.

**Why it matters:**
String operations are fundamental in text processing, data cleaning, and formatting output.

**Common String Methods:**
```python
text = "  Hello, World!  "

# Case conversion
print(text.upper())       # "  HELLO, WORLD!  "
print(text.lower())       # "  hello, world!  "
print(text.title())       # "  Hello, World!  "
print(text.capitalize())  # "  hello, world!  "
print(text.swapcase())    # "  hELLO, wORLD!  "

# Whitespace removal
print(text.strip())       # "Hello, World!"
print(text.lstrip())      # "Hello, World!  "
print(text.rstrip())      # "  Hello, World!"

# Searching
print(text.find("World")) # 9 (index, -1 if not found)
print(text.index("World")) # 9 (raises ValueError if not found)
print(text.count("o"))    # 2
print(text.startswith("  Hello"))  # True
print(text.endswith("!  "))        # True

# Replacement
print(text.replace("World", "Python"))  # "  Hello, Python!  "

# Splitting and joining
words = "apple,banana,cherry".split(",")  # ['apple', 'banana', 'cherry']
joined = "-".join(words)                  # "apple-banana-cherry"

# Checking
print("123".isdigit())    # True
print("abc".isalpha())    # True
print("abc123".isalnum()) # True
print("   ".isspace())    # True

# Formatting
name = "Alice"
age = 25
# f-strings (Python 3.6+)
print(f"My name is {name} and I'm {age}")

# format method
print("My name is {} and I'm {}".format(name, age))

# Old style
print("My name is %s and I'm %d" % (name, age))

# Padding and alignment
print("test".center(10, '*'))  # "***test***"
print("test".ljust(10, '-'))   # "test------"
print("test".rjust(10, '-'))   # "------test"
print("42".zfill(5))           # "00042"

# Multiline strings
multiline = '''Line 1
Line 2
Line 3'''
lines = multiline.splitlines()  # ['Line 1', 'Line 2', 'Line 3']
```

**String Slicing:**
```python
text = "Python Programming"

print(text[0])      # 'P'
print(text[-1])     # 'g'
print(text[0:6])    # 'Python'
print(text[7:])     # 'Programming'
print(text[:6])     # 'Python'
print(text[::2])    # 'Pto rgamn' (every 2nd char)
print(text[::-1])   # 'gnimmargorP nohtyP' (reverse)
```

**Key Takeaway:**
Strings are immutable. All methods return new strings. Know common methods: strip, split, join, replace, find, format.

**⚡ Interviewer Expects:**
- Know the most common methods and their return types
- Understand string immutability and its implications
- Know f-strings (Python 3.6+) as the preferred formatting method

**🔍 Follow-up Questions:**
1. How do you efficiently concatenate many strings in Python?
2. What is the difference between `find()` and `index()`?
3. How do you reverse a string in Python?

**⚠️ Common Mistakes:**
- String concatenation in a loop: `s += str(i)` is O(n²) — use `"".join()` instead
- Confusing `find()` (returns -1 if not found) with `index()` (raises ValueError)
- Forgetting that `split()` without args splits on any whitespace and removes empty strings

**🧠 Edge Cases / Pitfalls:**
- `"hello".split("")` raises `ValueError` — use `list("hello")` to split into characters
- `"  ".split()` returns `[]` (empty list), but `"  ".split(" ")` returns `['', '', '']`
- `str.join()` is called on the separator, not the list: `", ".join(["a", "b"])` not `["a","b"].join(", ")`

---

### Q20. break, continue, pass 🟢

**Definition:**
- **break**: Exits the loop immediately
- **continue**: Skips current iteration, continues with next
- **pass**: Does nothing, placeholder statement

**Why it matters:**
These control flow statements are essential for loop manipulation and handling specific conditions.

**break - Exit Loop:**
```python
# Find first even number
numbers = [1, 3, 5, 6, 7, 8, 9]
for num in numbers:
    if num % 2 == 0:
        print(f"Found even number: {num}")
        break  # Exit loop immediately
    print(f"Checking {num}")

# Output:
# Checking 1
# Checking 3
# Checking 5
# Found even number: 6

# Break with while
count = 0
while True:
    count += 1
    if count > 5:
        break
    print(count)

# Break in nested loops (only breaks innermost)
for i in range(3):
    for j in range(3):
        if j == 1:
            break  # Only breaks inner loop
        print(f"i={i}, j={j}")
```

**continue - Skip Iteration:**
```python
# Skip odd numbers
for num in range(10):
    if num % 2 != 0:
        continue  # Skip rest of iteration, go to next
    print(num)  # Only even numbers printed

# Skip negative numbers
numbers = [1, -2, 3, -4, 5]
for num in numbers:
    if num < 0:
        continue
    print(num)  # Output: 1, 3, 5
```

**pass - Placeholder:**
```python
# Empty function (to be implemented later)
def future_function():
    pass  # TODO: implement this

# Empty class
class EmptyClass:
    pass

# Conditional placeholder
for num in range(10):
    if num % 2 == 0:
        pass  # TODO: handle even numbers
    else:
        print(f"{num} is odd")

# Can't have empty blocks in Python
if condition:
    pass  # Required if block is empty
```

**else with loops:**
```python
# else executes if loop completes normally (no break)
for num in [1, 3, 5, 7]:
    if num % 2 == 0:
        print("Found even number")
        break
else:
    print("No even number found")  # This executes

# With break
for num in [1, 2, 3, 4]:
    if num % 2 == 0:
        print("Found even number")
        break
else:
    print("No even number found")  # This doesn't execute
```

**Practical Examples:**
```python
# Search with break
def find_item(items, target):
    for item in items:
        if item == target:
            return f"Found {target}"
    return f"{target} not found"

# Validation with continue
def process_valid_data(data_list):
    results = []
    for data in data_list:
        if not validate(data):
            continue  # Skip invalid data
        results.append(process(data))
    return results

# Placeholder for future implementation
def complex_algorithm():
    pass  # Will implement this next sprint
```

**Key Takeaway:**
Use `break` to exit loops, `continue` to skip iterations, `pass` as placeholder. Loops can have `else` clause.

**⚡ Interviewer Expects:**
- Clear distinction between all three with examples
- Explain the `else` clause on loops (runs when loop completes without `break`)
- Know that `pass` is a no-op placeholder for syntactically required blocks

**🔍 Follow-up Questions:**
1. What does the `else` clause on a `for` loop do?
2. How do you break out of nested loops in Python?
3. What is the difference between `pass`, `continue`, and `return` in a loop?

**⚠️ Common Mistakes:**
- Thinking loop `else` runs when the loop body is empty — it runs when no `break` occurred
- Using `pass` when `continue` is needed (or vice versa)
- Not knowing that `break` only exits the innermost loop

**🧠 Edge Cases / Pitfalls:**
- `for/else` and `while/else` — the `else` is skipped if `break` was executed
- To break out of nested loops, use a flag variable, `return`, or `raise` an exception
- `pass` in a class body is valid: `class Empty: pass` creates a valid empty class

---
\n### Q21. Decorators 🟡

**Definition:**
Decorators are functions that modify the behavior of other functions or classes without changing their source code. They use the `@decorator_name` syntax.

**Why it matters:**
Decorators enable code reuse, separation of concerns, and cleaner syntax for cross-cutting concerns like logging, authentication, and caching.

**Basic Decorator:**
```python
# Simple decorator
def my_decorator(func):
    def wrapper():
        print("Before function call")
        func()
        print("After function call")
    return wrapper

@my_decorator
def say_hello():
    print("Hello!")

say_hello()
# Output:
# Before function call
# Hello!
# After function call

# Equivalent to:
# say_hello = my_decorator(say_hello)
```

**Decorator with Arguments:**
```python
def repeat(times):
    def decorator(func):
        def wrapper(*args, **kwargs):
            for _ in range(times):
                result = func(*args, **kwargs)
            return result
        return wrapper
    return decorator

@repeat(times=3)
def greet(name):
    print(f"Hello, {name}!")

greet("Alice")
# Output:
# Hello, Alice!
# Hello, Alice!
# Hello, Alice!
```

**Practical Examples:**
```python
import time
from functools import wraps

# 1. Timing decorator
def timer(func):
    @wraps(func)  # Preserves original function metadata
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        print(f"{func.__name__} took {end - start:.4f} seconds")
        return result
    return wrapper

@timer
def slow_function():
    time.sleep(1)
    return "Done"

# 2. Logging decorator
def log_calls(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        print(f"Calling {func.__name__} with args={args}, kwargs={kwargs}")
        result = func(*args, **kwargs)
        print(f"{func.__name__} returned {result}")
        return result
    return wrapper

@log_calls
def add(a, b):
    return a + b

add(5, 3)
# Output:
# Calling add with args=(5, 3), kwargs={}
# add returned 8

# 3. Authentication decorator
def require_auth(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        if not is_authenticated():
            raise PermissionError("Authentication required")
        return func(*args, **kwargs)
    return wrapper

@require_auth
def view_profile():
    return "Profile data"

# 4. Memoization (caching)
def memoize(func):
    cache = {}
    @wraps(func)
    def wrapper(*args):
        if args not in cache:
            cache[args] = func(*args)
        return cache[args]
    return wrapper

@memoize
def fibonacci(n):
    if n < 2:
        return n
    return fibonacci(n-1) + fibonacci(n-2)

# 5. Class decorator
def singleton(cls):
    instances = {}
    def get_instance(*args, **kwargs):
        if cls not in instances:
            instances[cls] = cls(*args, **kwargs)
        return instances[cls]
    return get_instance

@singleton
class Database:
    def __init__(self):
        print("Initializing database")

db1 = Database()  # Initializing database
db2 = Database()  # No output - returns same instance
print(db1 is db2)  # True
```

**Multiple Decorators:**
```python
@decorator1
@decorator2
def my_function():
    pass

# Equivalent to:
# my_function = decorator1(decorator2(my_function))
```

**Key Takeaway:**
Decorators provide elegant way to modify function behavior using @syntax, commonly used for logging, timing, authentication, and caching.

**⚡ Interviewer Expects:**
- Explain that `@decorator` is syntactic sugar for `func = decorator(func)`
- Show a complete decorator with `*args`, `**kwargs`, and `@wraps`
- Know practical use cases: logging, timing, authentication, caching, retry

**🔍 Follow-up Questions:**
1. What does `@functools.wraps` do and why is it important?
2. How do you write a decorator that accepts arguments?
3. What is the difference between a function decorator and a class decorator?

**⚠️ Common Mistakes:**
- Forgetting `@wraps(func)` — without it, the decorated function loses its `__name__`, `__doc__`, etc.
- Not returning the result from the wrapper: `return func(*args, **kwargs)`
- Confusing decorator order: `@d1 @d2 def f()` applies `d2` first, then `d1`

**🧠 Edge Cases / Pitfalls:**
- Decorators are applied at class/function definition time, not at call time
- A class can be used as a decorator if it implements `__call__`
- `@property` is itself a built-in decorator that uses the descriptor protocol

---

**Definition:**
Generators are functions that use `yield` to produce a sequence of values lazily — one at a time — instead of computing all values at once and returning a list.

**Why it matters:**
Generators are memory-efficient for large datasets. They are a key Python feature for writing scalable, performant code.

**Code Example:**
```python
# Regular function vs Generator
def get_squares_list(n):
    """Returns all squares at once - stores in memory"""
    return [x**2 for x in range(n)]

def get_squares_gen(n):
    """Yields squares one at a time - lazy evaluation"""
    for x in range(n):
        yield x**2

# Memory comparison
import sys
list_result = get_squares_list(1000000)
gen_result = get_squares_gen(1000000)

print(sys.getsizeof(list_result))  # ~8MB
print(sys.getsizeof(gen_result))   # ~112 bytes!

# Using a generator
gen = get_squares_gen(5)
print(next(gen))  # 0
print(next(gen))  # 1
print(next(gen))  # 4

# Iterating with for loop
for square in get_squares_gen(5):
    print(square)  # 0, 1, 4, 9, 16

# Generator expression (like list comprehension but lazy)
gen_expr = (x**2 for x in range(10))
print(type(gen_expr))  # <class 'generator'>

# Infinite generator
def infinite_counter(start=0):
    n = start
    while True:
        yield n
        n += 1

counter = infinite_counter()
print(next(counter))  # 0
print(next(counter))  # 1
print(next(counter))  # 2

# Generator with send() - two-way communication
def accumulator():
    total = 0
    while True:
        value = yield total
        if value is None:
            break
        total += value

acc = accumulator()
next(acc)          # Prime the generator
print(acc.send(10))  # 10
print(acc.send(20))  # 30
print(acc.send(5))   # 35

# Chaining generators (pipeline)
def read_data():
    for i in range(10):
        yield i

def filter_even(data):
    for item in data:
        if item % 2 == 0:
            yield item

def square(data):
    for item in data:
        yield item ** 2

# Pipeline: read → filter → transform
pipeline = square(filter_even(read_data()))
print(list(pipeline))  # [0, 4, 16, 36, 64]

# yield from (Python 3.3+)
def chain(*iterables):
    for it in iterables:
        yield from it

print(list(chain([1, 2], [3, 4], [5])))  # [1, 2, 3, 4, 5]
```

**Key Takeaway:**
Generators use `yield` to produce values lazily. They are memory-efficient (O(1) space) and ideal for large datasets, infinite sequences, and data pipelines.

**⚡ Interviewer Expects:**
- Explain lazy evaluation and why it saves memory
- Show the difference between `yield` and `return`
- Know generator expressions `()` vs list comprehensions `[]`

**🔍 Follow-up Questions:**
1. What is the difference between a generator and an iterator?
2. What happens when a generator function returns (not yields)?
3. How does `yield from` work and when would you use it?

**⚠️ Common Mistakes:**
- Trying to index a generator: `gen[0]` raises `TypeError` — generators are not subscriptable
- Forgetting that generators are single-use — once exhausted, they can't be restarted
- Confusing generator function (has `yield`) with generator object (returned by calling it)

**🧠 Edge Cases / Pitfalls:**
- `return value` in a generator raises `StopIteration(value)` — the value is accessible via `e.value`
- Generators maintain their local state between `yield` calls — this is their key feature
- `send(value)` sends a value INTO the generator (the `yield` expression evaluates to it)

---

### Q23. Iterators and Iterables 🟡

**Definition:**
- **Iterable**: Any object that can be looped over (has `__iter__()` method)
- **Iterator**: Object with `__iter__()` and `__next__()` that produces values one at a time

**Why it matters:**
Understanding iterators enables efficient memory usage and custom iterable objects.

**Code Example:**
```python
# Iterable vs Iterator
my_list = [1, 2, 3]
my_iter = iter(my_list)

print(next(my_iter))  # 1
print(next(my_iter))  # 2
print(next(my_iter))  # 3
# print(next(my_iter))  # StopIteration

# Custom Iterator
class Counter:
    def __init__(self, start, end):
        self.current = start
        self.end = end
    
    def __iter__(self):
        return self
    
    def __next__(self):
        if self.current > self.end:
            raise StopIteration
        self.current += 1
        return self.current - 1

for num in Counter(1, 5):
    print(num)
```

**Key Takeaway:**
All iterators are iterables, but not all iterables are iterators. Use `iter()` and `next()`.

**⚡ Interviewer Expects:**
- Distinguish iterable (`__iter__`) from iterator (`__iter__` + `__next__`)
- Explain the iterator protocol and `StopIteration`
- Know that `for` loops call `iter()` then repeatedly call `next()`

**🔍 Follow-up Questions:**
1. What is the iterator protocol in Python?
2. Can you iterate over the same iterator twice?
3. What is the difference between `iter(obj)` and `obj.__iter__()`?

**⚠️ Common Mistakes:**
- Thinking lists are iterators — they're iterables but not iterators (no `__next__`)
- Trying to reuse an exhausted iterator — it stays exhausted; create a new one
- Forgetting that `for` loops automatically handle `StopIteration`

**🧠 Edge Cases / Pitfalls:**
- `iter(callable, sentinel)` — two-argument form calls callable until it returns sentinel
- A generator is both an iterable AND an iterator (has both `__iter__` and `__next__`)
- `zip`, `map`, `filter` return iterators — they can only be consumed once

---

### Q24. Context Managers 🟡

**Definition:**
Manage resources using `with` statement via `__enter__` and `__exit__` methods.

**Why it matters:**
Ensures proper cleanup even when exceptions occur, prevents resource leaks.

**Code Example:**
```python
# Built-in context manager
with open('file.txt', 'r') as f:
    content = f.read()
# File automatically closed

# Custom context manager
class DatabaseConnection:
    def __init__(self, db_name):
        self.db_name = db_name
    
    def __enter__(self):
        print(f"Connecting to {self.db_name}")
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        print(f"Closing {self.db_name}")
        return False

with DatabaseConnection("mydb") as db:
    print("Using database")

# Using contextlib
from contextlib import contextmanager
import time

@contextmanager
def timer(name):
    start = time.time()
    yield
    print(f"{name} took {time.time() - start:.4f}s")

with timer("Operation"):
    time.sleep(0.1)
```

**Key Takeaway:**
Use `with` for resource management. Implement `__enter__`/`__exit__` or use `@contextmanager`.

**⚡ Interviewer Expects:**
- Explain the context manager protocol (`__enter__`, `__exit__`)
- Show both class-based and `@contextmanager` approaches
- Know that `__exit__` receives exception info and can suppress exceptions

**🔍 Follow-up Questions:**
1. What are the parameters of `__exit__` and what does returning `True` do?
2. How do you create a context manager using `contextlib`?
3. Can you use multiple context managers in a single `with` statement?

**⚠️ Common Mistakes:**
- Forgetting that `__exit__` must return `True` to suppress exceptions (returning `None`/`False` re-raises)
- Not handling exceptions in `__exit__` — the `exc_type` parameter is `None` if no exception occurred
- Using `contextlib.suppress()` when you actually need to handle the exception

**🧠 Edge Cases / Pitfalls:**
- `with A() as a, B() as b:` is equivalent to nested `with` statements
- If `__enter__` raises, `__exit__` is NOT called
- `@contextmanager` — code before `yield` is `__enter__`, code after is `__exit__`; use `try/finally` for cleanup

---

**Definition:**
- **Shallow Copy**: Creates a new object but references the same nested objects (one level deep)
- **Deep Copy**: Creates a completely independent copy of the object and all nested objects recursively

**Why it matters:**
Misunderstanding copy behavior leads to subtle bugs where modifying a "copy" unexpectedly changes the original.

**Code Example:**
```python
import copy

# Assignment - NOT a copy (same reference)
original = [[1, 2, 3], [4, 5, 6]]
reference = original
reference[0][0] = 99
print(original)  # [[99, 2, 3], [4, 5, 6]] - Original changed!

# Shallow copy - new outer object, same inner references
original = [[1, 2, 3], [4, 5, 6]]
shallow = copy.copy(original)
# Also: shallow = original.copy() or shallow = original[:]

shallow[0][0] = 99   # Modifies inner list (shared reference)
shallow.append([7, 8, 9])  # Only affects shallow copy

print(original)  # [[99, 2, 3], [4, 5, 6]] - Inner list changed!
print(shallow)   # [[99, 2, 3], [4, 5, 6], [7, 8, 9]]

# Deep copy - completely independent
original = [[1, 2, 3], [4, 5, 6]]
deep = copy.deepcopy(original)

deep[0][0] = 99   # Does NOT affect original
deep.append([7, 8, 9])

print(original)  # [[1, 2, 3], [4, 5, 6]] - Unchanged!
print(deep)      # [[99, 2, 3], [4, 5, 6], [7, 8, 9]]

# With custom objects
class Address:
    def __init__(self, city):
        self.city = city

class Person:
    def __init__(self, name, address):
        self.name = name
        self.address = address

addr = Address("NYC")
person1 = Person("Alice", addr)

# Shallow copy
person2 = copy.copy(person1)
person2.name = "Bob"          # Only affects person2
person2.address.city = "LA"   # Affects BOTH (shared address object)

print(person1.name)         # Alice (unchanged)
print(person1.address.city) # LA (changed! shared reference)

# Deep copy
person3 = copy.deepcopy(person1)
person3.address.city = "Chicago"

print(person1.address.city)  # LA (unchanged)
print(person3.address.city)  # Chicago

# When to use each
# Shallow: when inner objects are immutable (strings, numbers, tuples)
names = ["Alice", "Bob", "Charlie"]
names_copy = names.copy()  # Safe - strings are immutable

# Deep: when inner objects are mutable and you need full independence
matrix = [[1, 2], [3, 4]]
matrix_copy = copy.deepcopy(matrix)  # Safe - fully independent
```

**Key Takeaway:**
Shallow copy creates new container but shares inner objects. Deep copy creates fully independent clone. Use `copy.copy()` for shallow, `copy.deepcopy()` for deep.

**⚡ Interviewer Expects:**
- Clear explanation with a nested list/object example
- Know multiple ways to shallow copy: `copy.copy()`, `.copy()`, `[:]`, `list()`, `dict()`
- Understand when each is appropriate

**🔍 Follow-up Questions:**
1. What are the different ways to create a shallow copy of a list?
2. When would you use a shallow copy vs a deep copy?
3. How does `copy.deepcopy()` handle circular references?

**⚠️ Common Mistakes:**
- Using `=` and thinking it's a copy — it's just another reference to the same object
- Using shallow copy for nested mutable objects and being surprised when originals change
- Not knowing that `deepcopy` is significantly slower than `copy` for large objects

**🧠 Edge Cases / Pitfalls:**
- `copy.deepcopy()` handles circular references by keeping a memo dict of already-copied objects
- Custom objects can define `__copy__()` and `__deepcopy__()` to control copy behavior
- `dict.copy()` and `list.copy()` are shallow copies — same as `copy.copy()`

---

### Q26. `__init__` vs `__new__` 🟡

**Definition:**
- `__new__`: Creates instance (runs first)
- `__init__`: Initializes instance (runs second)

**Code Example:**
```python
class MyClass:
    def __new__(cls, *args):
        print("__new__ called")
        return super().__new__(cls)
    
    def __init__(self, value):
        print("__init__ called")
        self.value = value

obj = MyClass(10)
# __new__ called
# __init__ called

# Singleton using __new__
class Singleton:
    _instance = None
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

s1 = Singleton()
s2 = Singleton()
print(s1 is s2)  # True
```

**Key Takeaway:**
`__new__` creates, `__init__` initializes. Use `__new__` for singletons and immutable types.

**⚡ Interviewer Expects:**
- Explain the two-step object creation: `__new__` allocates, `__init__` initializes
- Know that `__new__` must return an instance; `__init__` receives it as `self`
- Show practical use: Singleton pattern, subclassing immutable types

**🔍 Follow-up Questions:**
1. When would you override `__new__` instead of `__init__`?
2. How do you subclass an immutable type like `int` or `str`?
3. What happens if `__new__` returns an instance of a different class?

**⚠️ Common Mistakes:**
- Overriding `__new__` when `__init__` would suffice — `__new__` is rarely needed
- Forgetting to call `super().__new__(cls)` in `__new__` — returns `None`, causing `__init__` to fail
- Confusing `__new__` (class method) with `__init__` (instance method)

**🧠 Edge Cases / Pitfalls:**
- If `__new__` returns an instance of a different class, `__init__` of the original class is NOT called
- Subclassing `int`: `class MyInt(int): def __new__(cls, val): return super().__new__(cls, val * 2)`
- `__new__` is implicitly a static method (receives `cls`, not `self`)

---

### Q27. Pickling and Unpickling 🟡

**Definition:**
Serializing Python objects to bytes (pickle) and deserializing (unpickle).

**Code Example:**
```python
import pickle

# Pickle data
data = {'name': 'Alice', 'scores': [95, 87, 91]}
with open('data.pkl', 'wb') as f:
    pickle.dump(data, f)

# Unpickle data
with open('data.pkl', 'rb') as f:
    loaded = pickle.load(f)
print(loaded)

# Pickle to/from bytes
pickled = pickle.dumps(data)
unpickled = pickle.loads(pickled)

# Custom objects
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

person = Person("Bob", 30)
pickled_person = pickle.dumps(person)
loaded_person = pickle.loads(pickled_person)
```

**Security Warning:** Never unpickle untrusted data - can execute arbitrary code!

**Key Takeaway:**
Use `dump/load` for files, `dumps/loads` for bytes. Pickle is Python-specific; use JSON for interoperability.

**⚡ Interviewer Expects:**
- Explain the security risk of unpickling untrusted data
- Know `dump`/`load` (file) vs `dumps`/`loads` (bytes/string)
- Compare pickle vs JSON: pickle handles Python objects, JSON is language-agnostic

**🔍 Follow-up Questions:**
1. Why is it dangerous to unpickle data from untrusted sources?
2. What types can be pickled? What cannot?
3. When would you use pickle over JSON?

**⚠️ Common Mistakes:**
- Unpickling data from untrusted sources — can execute arbitrary code (security vulnerability)
- Using pickle for cross-language data exchange — use JSON, MessagePack, or Protocol Buffers instead
- Not knowing that lambda functions and file handles cannot be pickled

**🧠 Edge Cases / Pitfalls:**
- Pickle protocol versions: higher versions are more efficient but less backward-compatible
- `pickle.HIGHEST_PROTOCOL` for best performance; `protocol=2` for Python 2 compatibility
- Custom `__getstate__`/`__setstate__` methods control what gets pickled

---

**Definition:**
- **Multithreading**: Multiple threads within the same process, sharing memory space
- **Multiprocessing**: Multiple separate processes, each with its own memory space

**Why it matters:**
Critical for writing concurrent Python programs. The GIL makes this choice especially important in Python.

**Code Example:**
```python
import threading
import multiprocessing
import time

# CPU-bound task
def cpu_task(n):
    """Heavy computation"""
    count = 0
    for i in range(n):
        count += i * i
    return count

# I/O-bound task
def io_task(seconds):
    """Simulates I/O wait"""
    time.sleep(seconds)
    return f"Done after {seconds}s"

# --- MULTITHREADING ---
# Good for I/O-bound tasks (network, file, database)
def run_with_threads():
    threads = []
    start = time.time()
    
    for i in range(4):
        t = threading.Thread(target=io_task, args=(1,))
        threads.append(t)
        t.start()
    
    for t in threads:
        t.join()
    
    print(f"Threads: {time.time() - start:.2f}s")  # ~1s (concurrent I/O)

# Thread with return value using Queue
from queue import Queue

def worker(q, n):
    result = cpu_task(n)
    q.put(result)

q = Queue()
t = threading.Thread(target=worker, args=(q, 1000000))
t.start()
t.join()
print(q.get())

# Thread synchronization
lock = threading.Lock()
counter = 0

def increment():
    global counter
    with lock:  # Thread-safe
        counter += 1

# --- MULTIPROCESSING ---
# Good for CPU-bound tasks (bypasses GIL)
def run_with_processes():
    processes = []
    start = time.time()
    
    for i in range(4):
        p = multiprocessing.Process(target=cpu_task, args=(1000000,))
        processes.append(p)
        p.start()
    
    for p in processes:
        p.join()
    
    print(f"Processes: {time.time() - start:.2f}s")  # Faster for CPU tasks

# Process Pool
with multiprocessing.Pool(processes=4) as pool:
    results = pool.map(cpu_task, [1000000, 2000000, 3000000, 4000000])
    print(results)

# Comparison
# | Feature          | Threading        | Multiprocessing  |
# |------------------|------------------|------------------|
# | Memory           | Shared           | Separate         |
# | GIL              | Limited by GIL   | Bypasses GIL     |
# | Best for         | I/O-bound        | CPU-bound        |
# | Overhead         | Low              | High             |
# | Communication    | Easy (shared)    | Harder (IPC)     |

if __name__ == '__main__':
    run_with_threads()
    run_with_processes()
```

**Key Takeaway:**
Use threading for I/O-bound tasks (GIL released during I/O). Use multiprocessing for CPU-bound tasks (bypasses GIL). Threading has lower overhead; multiprocessing has true parallelism.

**⚡ Interviewer Expects:**
- Explain the GIL and why it matters for this choice
- Clearly distinguish I/O-bound vs CPU-bound tasks
- Know `concurrent.futures` as the modern high-level API

**🔍 Follow-up Questions:**
1. What is the GIL and how does it affect threading?
2. When would you use `concurrent.futures.ThreadPoolExecutor` vs `ProcessPoolExecutor`?
3. How do threads communicate with each other safely?

**⚠️ Common Mistakes:**
- Using threads for CPU-bound tasks expecting speedup — GIL prevents true parallelism
- Not using thread synchronization (locks) when accessing shared mutable state
- Forgetting `if __name__ == '__main__':` guard for multiprocessing on Windows

**🧠 Edge Cases / Pitfalls:**
- Thread safety: `+=` on a shared variable is NOT atomic in Python (read-modify-write)
- `multiprocessing.Pool` uses pickle to pass data between processes — unpicklable objects fail
- `asyncio` is a third option for I/O-bound concurrency with even lower overhead than threads

---

### Q29. GIL (Global Interpreter Lock) 🟡

**Definition:**
The GIL is a mutex in CPython that allows only one thread to execute Python bytecode at a time, even on multi-core systems.

**Why it matters:**
The GIL is one of Python's most discussed limitations. Understanding it explains why Python threads don't achieve true CPU parallelism.

**Code Example:**
```python
import threading
import time

# GIL prevents true parallel CPU execution
def count_up(n):
    count = 0
    for _ in range(n):
        count += 1
    return count

# Single thread
start = time.time()
count_up(100_000_000)
single_time = time.time() - start
print(f"Single thread: {single_time:.2f}s")

# Two threads (NOT faster for CPU-bound due to GIL)
start = time.time()
t1 = threading.Thread(target=count_up, args=(50_000_000,))
t2 = threading.Thread(target=count_up, args=(50_000_000,))
t1.start()
t2.start()
t1.join()
t2.join()
thread_time = time.time() - start
print(f"Two threads: {thread_time:.2f}s")  # Similar or SLOWER than single!

# GIL IS released during I/O operations
import urllib.request

def fetch_url(url):
    urllib.request.urlopen(url)  # GIL released here!

# Threads ARE effective for I/O-bound work
urls = ["http://example.com"] * 4
threads = [threading.Thread(target=fetch_url, args=(url,)) for url in urls]
for t in threads:
    t.start()
for t in threads:
    t.join()

# GIL is also released for:
# - time.sleep()
# - File I/O
# - Network I/O
# - C extensions (numpy, etc.)

# Workarounds for CPU-bound parallelism:
# 1. multiprocessing (separate processes, no GIL)
import multiprocessing
with multiprocessing.Pool(4) as pool:
    results = pool.map(count_up, [25_000_000] * 4)

# 2. C extensions (numpy bypasses GIL)
import numpy as np
arr = np.arange(100_000_000)
result = np.sum(arr)  # Fast - runs in C, GIL released

# 3. concurrent.futures
from concurrent.futures import ThreadPoolExecutor, ProcessPoolExecutor

# For I/O-bound
with ThreadPoolExecutor(max_workers=4) as executor:
    futures = [executor.submit(time.sleep, 1) for _ in range(4)]

# For CPU-bound
with ProcessPoolExecutor(max_workers=4) as executor:
    futures = [executor.submit(count_up, 25_000_000) for _ in range(4)]
```

**Key Takeaway:**
The GIL allows only one thread to run Python bytecode at a time. It's released during I/O. Use `multiprocessing` or C extensions (numpy) for CPU-bound parallelism.

**⚡ Interviewer Expects:**
- Explain what the GIL is and WHY it exists (memory safety in CPython's reference counting)
- Know when the GIL IS released (I/O, C extensions, `time.sleep`)
- Know the workarounds: multiprocessing, C extensions, PyPy

**🔍 Follow-up Questions:**
1. Why does the GIL exist? What problem does it solve?
2. Does the GIL affect multiprocessing?
3. How does numpy bypass the GIL?

**⚠️ Common Mistakes:**
- Thinking the GIL makes Python thread-safe — it doesn't! Race conditions still occur
- Thinking removing the GIL would make Python faster — single-threaded performance would decrease
- Not knowing that PyPy also has a GIL (though there's a STM branch)

**🧠 Edge Cases / Pitfalls:**
- The GIL is released every 100 bytecode instructions (Python 3.2+: every 5ms) — threads DO switch
- C extensions can release the GIL: `Py_BEGIN_ALLOW_THREADS` / `Py_END_ALLOW_THREADS`
- Python 3.13+ has experimental "free-threaded" mode (no GIL) — `python3.13t`

---

### Q30. Monkey Patching 🟡

**Definition:**
Dynamically modifying classes/modules at runtime.

**Code Example:**
```python
# Original class
class Calculator:
    def add(self, a, b):
        return a + b

# Monkey patch - add method
Calculator.multiply = lambda self, a, b: a * b

calc = Calculator()
print(calc.multiply(5, 3))  # 15

# Monkey patch - replace method
Calculator.add = lambda self, a, b: a + b + 100
print(calc.add(5, 3))  # 108

# For testing
from unittest.mock import patch

def fetch_api():
    return "real data"

with patch('__main__.fetch_api', return_value="mock data"):
    print(fetch_api())  # "mock data"
```

**Key Takeaway:**
Useful for testing and hotfixes. Use `unittest.mock` for safe patching. Avoid in production.

**⚡ Interviewer Expects:**
- Explain what monkey patching is and when it's used
- Know `unittest.mock.patch` as the safe, test-focused approach
- Understand the risks: makes code unpredictable, hard to debug

**🔍 Follow-up Questions:**
1. What are the risks of monkey patching in production code?
2. How does `unittest.mock.patch` work as a context manager?
3. What is the difference between monkey patching and subclassing?

**⚠️ Common Mistakes:**
- Using monkey patching in production instead of proper design patterns
- Forgetting to restore the original method after patching (use `with patch(...)` to auto-restore)
- Patching the wrong namespace — patch where the name is USED, not where it's defined

**🧠 Edge Cases / Pitfalls:**
- `patch('module.ClassName.method')` vs `patch.object(instance, 'method')` — different targets
- Monkey patching can break if the library updates its internal structure
- Thread safety: monkey patching is not thread-safe if multiple threads access the patched code

---

**Definition:**
- **Instance method**: Takes `self`, operates on instance data (most common)
- **Class method**: Takes `cls`, operates on class data, decorated with `@classmethod`
- **Static method**: Takes neither `self` nor `cls`, utility function, decorated with `@staticmethod`

**Why it matters:**
Choosing the right method type makes code cleaner and communicates intent clearly.

**Code Example:**
```python
class Employee:
    company = "TechCorp"  # Class variable
    employee_count = 0
    
    def __init__(self, name, salary):
        self.name = name        # Instance variable
        self.salary = salary
        Employee.employee_count += 1
    
    # Instance method - needs self, accesses instance data
    def get_info(self):
        return f"{self.name} earns {self.salary} at {self.company}"
    
    def give_raise(self, amount):
        self.salary += amount
    
    # Class method - needs cls, accesses/modifies class data
    @classmethod
    def get_employee_count(cls):
        return cls.employee_count
    
    @classmethod
    def from_string(cls, emp_string):
        """Alternative constructor"""
        name, salary = emp_string.split("-")
        return cls(name, int(salary))
    
    @classmethod
    def change_company(cls, new_name):
        cls.company = new_name
    
    # Static method - no self or cls, utility function
    @staticmethod
    def is_valid_salary(salary):
        return 0 < salary < 10_000_000
    
    @staticmethod
    def calculate_tax(salary):
        return salary * 0.3

# Usage
emp1 = Employee("Alice", 50000)
emp2 = Employee("Bob", 60000)

# Instance method - called on instance
print(emp1.get_info())  # Alice earns 50000 at TechCorp
emp1.give_raise(5000)

# Class method - called on class or instance
print(Employee.get_employee_count())  # 2
emp3 = Employee.from_string("Charlie-70000")  # Alternative constructor
print(emp3.name)  # Charlie

# Static method - called on class or instance
print(Employee.is_valid_salary(50000))  # True
print(Employee.calculate_tax(50000))    # 15000.0

# Key differences
# Instance: emp.method()     → self = emp
# Class:    Emp.method()     → cls = Emp
# Static:   Emp.method()     → no implicit first arg

# When to use each:
# Instance: when you need to access/modify instance state
# Class:    when you need to access/modify class state, or alternative constructors
# Static:   when the function is related to the class but doesn't need class/instance data
```

**Key Takeaway:**
Instance methods use `self`, class methods use `cls` with `@classmethod`, static methods use neither with `@staticmethod`. Use class methods for alternative constructors, static methods for utilities.

**⚡ Interviewer Expects:**
- Clear distinction between all three with examples
- Know that `@classmethod` is used for alternative constructors (factory methods)
- Understand that `@staticmethod` is just a regular function namespaced in the class

**🔍 Follow-up Questions:**
1. Can you call an instance method on the class itself (without an instance)?
2. What is the difference between `@classmethod` and `@staticmethod`?
3. How would you implement an alternative constructor using `@classmethod`?

**⚠️ Common Mistakes:**
- Using `@staticmethod` when `@classmethod` is needed (e.g., when subclassing matters)
- Calling `self.class_method()` vs `ClassName.class_method()` — both work but the latter is clearer
- Forgetting that `@classmethod` receives the actual class (not always the base class) when called on a subclass

**🧠 Edge Cases / Pitfalls:**
- `@classmethod` with inheritance: `cls` refers to the subclass when called on a subclass — enables polymorphic factory methods
- `@staticmethod` doesn't participate in inheritance polymorphism — it's just a function
- You can call `ClassName.instance_method(instance)` explicitly — Python doesn't prevent it

---

### Q32. Property Decorator 🟡

**Definition:**
`@property` allows you to define methods that are accessed like attributes, enabling controlled access to instance variables (getters, setters, deleters).

**Why it matters:**
Enables encapsulation without changing the public API. You can add validation, computation, or logging to attribute access transparently.

**Code Example:**
```python
class Temperature:
    def __init__(self, celsius=0):
        self._celsius = celsius  # Private attribute (convention)
    
    # Getter - accessed as attribute
    @property
    def celsius(self):
        return self._celsius
    
    # Setter - validates before setting
    @celsius.setter
    def celsius(self, value):
        if value < -273.15:
            raise ValueError(f"Temperature {value}°C is below absolute zero!")
        self._celsius = value
    
    # Deleter
    @celsius.deleter
    def celsius(self):
        print("Deleting temperature")
        del self._celsius
    
    # Computed property (no setter needed)
    @property
    def fahrenheit(self):
        return self._celsius * 9/5 + 32
    
    @property
    def kelvin(self):
        return self._celsius + 273.15

# Usage
temp = Temperature(25)
print(temp.celsius)     # 25 (calls getter)
print(temp.fahrenheit)  # 77.0 (computed)
print(temp.kelvin)      # 298.15 (computed)

temp.celsius = 100      # Calls setter
print(temp.celsius)     # 100

# temp.celsius = -300   # ValueError: below absolute zero

del temp.celsius        # Calls deleter

# Practical example: Lazy loading
class Circle:
    def __init__(self, radius):
        self._radius = radius
        self._area = None  # Cached value
    
    @property
    def radius(self):
        return self._radius
    
    @radius.setter
    def radius(self, value):
        if value < 0:
            raise ValueError("Radius cannot be negative")
        self._radius = value
        self._area = None  # Invalidate cache
    
    @property
    def area(self):
        if self._area is None:
            import math
            self._area = math.pi * self._radius ** 2
        return self._area

c = Circle(5)
print(c.area)    # Computed and cached
print(c.area)    # Returns cached value
c.radius = 10    # Cache invalidated
print(c.area)    # Recomputed

# Without @property (old style - breaks API)
class OldStyle:
    def get_name(self):
        return self._name
    def set_name(self, value):
        self._name = value

# With @property (clean API)
class NewStyle:
    @property
    def name(self):
        return self._name
    
    @name.setter
    def name(self, value):
        self._name = value.strip()
```

**Key Takeaway:**
`@property` creates managed attributes with getter/setter/deleter. Enables validation and computed attributes while maintaining clean attribute-access syntax.

**⚡ Interviewer Expects:**
- Explain the getter/setter/deleter pattern
- Show validation in the setter
- Know that `@property` uses the descriptor protocol internally

**🔍 Follow-up Questions:**
1. How does `@property` differ from a regular attribute?
2. What is the difference between `@property` and `@cached_property`?
3. How do you make a read-only property?

**⚠️ Common Mistakes:**
- Forgetting to use `self._name` (private) vs `self.name` (public) — using `self.name` in the setter causes infinite recursion!
- Not defining a setter when one is needed — `AttributeError: can't set attribute`
- Overusing `@property` for simple attributes that don't need validation

**🧠 Edge Cases / Pitfalls:**
- `@cached_property` (Python 3.8+) computes once and caches — great for expensive computations
- A read-only property: define only the getter, no setter — assignment raises `AttributeError`
- `@property` on a class method doesn't work as expected — use `classproperty` pattern or descriptors

---

### Q33. Python Memory Management 🟡

**Definition:**
Python manages memory automatically through reference counting, a cyclic garbage collector, and memory pools (via the `pymalloc` allocator).

**Why it matters:**
Understanding memory management helps write memory-efficient code and debug memory leaks.

**Code Example:**
```python
import sys
import gc

# 1. Reference Counting
a = [1, 2, 3]
print(sys.getrefcount(a))  # 2 (a + getrefcount arg)

b = a  # Increment ref count
print(sys.getrefcount(a))  # 3

del b  # Decrement ref count
print(sys.getrefcount(a))  # 2

# When ref count reaches 0, memory is freed immediately
c = [1, 2, 3]
del c  # Freed immediately (ref count = 0)

# 2. Memory Pools (pymalloc)
# Python pre-allocates memory pools for small objects (<= 512 bytes)
# This avoids frequent OS memory allocation calls

# 3. Object Interning
# Small integers (-5 to 256) are cached
x = 100
y = 100
print(x is y)  # True (same object)

x = 1000
y = 1000
print(x is y)  # False (different objects)

# Short strings are interned
s1 = "hello"
s2 = "hello"
print(s1 is s2)  # True (interned)

# 4. Memory usage
import tracemalloc

tracemalloc.start()

# Your code here
data = [i for i in range(100000)]

snapshot = tracemalloc.take_snapshot()
top_stats = snapshot.statistics('lineno')
for stat in top_stats[:3]:
    print(stat)

tracemalloc.stop()

# 5. Memory-efficient patterns
# Use generators instead of lists for large data
def large_data_gen():
    for i in range(1_000_000):
        yield i  # Only one value in memory at a time

# Use __slots__ for many instances
class Point:
    __slots__ = ['x', 'y']
    def __init__(self, x, y):
        self.x = x
        self.y = y

# 6. Circular references (handled by GC, not ref counting)
class Node:
    def __init__(self, value):
        self.value = value
        self.next = None

a = Node(1)
b = Node(2)
a.next = b
b.next = a  # Circular reference!
# del a, b  # Ref count > 0, but GC will collect these

# Force garbage collection
collected = gc.collect()
print(f"Collected {collected} objects")

# 7. Memory profiling
# pip install memory-profiler
# @profile decorator shows line-by-line memory usage
```

**Key Takeaway:**
Python uses reference counting (immediate deallocation) + cyclic GC (for circular references) + memory pools (for small objects). Use generators, `__slots__`, and avoid circular references for efficiency.

**⚡ Interviewer Expects:**
- Explain reference counting as the primary mechanism
- Know that cyclic GC handles circular references that ref counting can't
- Mention memory pools (pymalloc) for small object optimization

**🔍 Follow-up Questions:**
1. What is reference counting and what are its limitations?
2. How does Python handle circular references?
3. What tools can you use to profile memory usage in Python?

**⚠️ Common Mistakes:**
- Thinking Python has no memory leaks — circular references with `__del__` can cause leaks
- Not knowing that `del x` doesn't necessarily free memory immediately (just decrements ref count)
- Confusing reference counting with garbage collection — they're complementary mechanisms

**🧠 Edge Cases / Pitfalls:**
- `sys.getrefcount(x)` always returns at least 2 (the variable + the function argument)
- Objects with `__del__` methods in circular references were not collected before Python 3.4
- `tracemalloc` module (Python 3.4+) is the standard tool for memory profiling

---

### Q34. Garbage Collection 🟡

**Definition:**
Python uses reference counting + cyclic GC to reclaim memory.

**Code Example:**
```python
import sys
import gc

# Reference counting
a = [1, 2, 3]
print(sys.getrefcount(a) - 1)  # 1

b = a
print(sys.getrefcount(a) - 1)  # 2

del b
print(sys.getrefcount(a) - 1)  # 1

# Garbage collector
print(gc.isenabled())  # True
print(gc.get_threshold())  # (700, 10, 10)

# Force collection
collected = gc.collect()
print(f"Collected {collected} objects")

# Track objects
all_objects = len(gc.get_objects())
print(f"Total tracked objects: {all_objects}")
```

**Key Takeaway:**
Automatic memory management via ref counting + GC. Use `gc.collect()` for manual control.

**⚡ Interviewer Expects:**
- Explain the two-tier system: reference counting + cyclic GC
- Know the three generations and when collection is triggered
- Understand when to use `gc.disable()` for performance-critical code

**🔍 Follow-up Questions:**
1. What are the three generations in Python's garbage collector?
2. When would you disable the garbage collector?
3. How do you detect memory leaks using the `gc` module?

**⚠️ Common Mistakes:**
- Thinking `gc.collect()` frees all memory — it only collects cyclic garbage; ref-counted objects are freed immediately
- Not knowing that `gc` is disabled in some performance-critical applications (e.g., Instagram's Python server)
- Confusing `gc.collect()` return value (number of unreachable objects) with bytes freed

**🧠 Edge Cases / Pitfalls:**
- Generation 0 is collected most frequently (new objects), Generation 2 least frequently (long-lived)
- `gc.get_referrers(obj)` shows what's keeping an object alive — useful for debugging leaks
- `weakref` module allows references that don't prevent garbage collection

---

**Definition:**
Regular expressions (regex) are patterns used to match, search, and manipulate strings. Python's `re` module provides full regex support.

**Why it matters:**
Essential for text processing, data validation, parsing, and extraction. A common interview topic for string manipulation tasks.

**Code Example:**
```python
import re

text = "Hello, my email is alice@example.com and phone is 555-123-4567"

# re.search() - Find first match anywhere in string
match = re.search(r'\d{3}-\d{3}-\d{4}', text)
if match:
    print(match.group())  # 555-123-4567
    print(match.start())  # Start index
    print(match.end())    # End index

# re.match() - Match only at beginning of string
result = re.match(r'Hello', text)
print(result.group() if result else "No match")  # Hello

# re.findall() - Find all matches, return list
emails = re.findall(r'[\w.+-]+@[\w-]+\.[a-zA-Z]+', text)
print(emails)  # ['alice@example.com']

numbers = re.findall(r'\d+', text)
print(numbers)  # ['555', '123', '4567']

# re.finditer() - Find all matches, return iterator of match objects
for match in re.finditer(r'\d+', text):
    print(f"Found {match.group()} at position {match.start()}")

# re.sub() - Replace matches
cleaned = re.sub(r'\d{3}-\d{3}-\d{4}', '[PHONE]', text)
print(cleaned)  # Hello, my email is alice@example.com and phone is [PHONE]

# re.split() - Split by pattern
parts = re.split(r'[,\s]+', "one, two,  three,four")
print(parts)  # ['one', 'two', 'three', 'four']

# Compile for reuse (better performance)
phone_pattern = re.compile(r'\d{3}-\d{3}-\d{4}')
result = phone_pattern.search(text)

# Common patterns
patterns = {
    r'\d+':           "One or more digits",
    r'\w+':           "One or more word chars (letters, digits, _)",
    r'\s+':           "One or more whitespace",
    r'^Hello':        "Starts with Hello",
    r'world$':        "Ends with world",
    r'[aeiou]':       "Any vowel",
    r'[^aeiou]':      "Any non-vowel",
    r'(cat|dog)':     "cat or dog",
    r'\b\w+\b':       "Whole word",
    r'(\d{4})-(\d{2})-(\d{2})': "Date YYYY-MM-DD",
}

# Groups and capturing
date_text = "Date: 2024-01-15"
match = re.search(r'(\d{4})-(\d{2})-(\d{2})', date_text)
if match:
    print(match.group(0))  # 2024-01-15 (full match)
    print(match.group(1))  # 2024 (year)
    print(match.group(2))  # 01 (month)
    print(match.group(3))  # 15 (day)

# Named groups
match = re.search(r'(?P<year>\d{4})-(?P<month>\d{2})-(?P<day>\d{2})', date_text)
if match:
    print(match.group('year'))   # 2024
    print(match.group('month'))  # 01

# Flags
text = "Hello WORLD"
matches = re.findall(r'hello', text, re.IGNORECASE)
print(matches)  # ['Hello']

# re.MULTILINE - ^ and $ match start/end of each line
multiline = "line1\nline2\nline3"
starts = re.findall(r'^\w+', multiline, re.MULTILINE)
print(starts)  # ['line1', 'line2', 'line3']

# Validation examples
def validate_email(email):
    pattern = r'^[\w.+-]+@[\w-]+\.[a-zA-Z]{2,}$'
    return bool(re.match(pattern, email))

def validate_phone(phone):
    pattern = r'^\+?1?\s?\(?\d{3}\)?[\s.-]?\d{3}[\s.-]?\d{4}$'
    return bool(re.match(pattern, phone))

print(validate_email("alice@example.com"))  # True
print(validate_email("invalid-email"))       # False
```

**Key Takeaway:**
Use `re.search()` for finding, `re.findall()` for all matches, `re.sub()` for replacing. Compile patterns with `re.compile()` for reuse. Use raw strings `r''` to avoid escape issues.

**⚡ Interviewer Expects:**
- Know the main functions: `search`, `match`, `findall`, `finditer`, `sub`, `split`
- Understand common metacharacters: `.`, `*`, `+`, `?`, `^`, `$`, `[]`, `()`
- Know when to use `re.compile()` for performance

**🔍 Follow-up Questions:**
1. What is the difference between `re.search()` and `re.match()`?
2. What are groups in regex and how do you use named groups?
3. What is a greedy vs non-greedy match?

**⚠️ Common Mistakes:**
- Not using raw strings `r'\d+'` — `'\d'` is just `d` in a regular string (backslash is consumed)
- Confusing `re.match()` (anchored to start) with `re.search()` (anywhere in string)
- Using regex for simple string operations that `str.find()` or `str.replace()` handle better

**🧠 Edge Cases / Pitfalls:**
- Greedy vs lazy: `.*` matches as much as possible; `.*?` matches as little as possible
- `re.DOTALL` flag makes `.` match newlines too (by default it doesn't)
- Catastrophic backtracking: poorly written regex can cause exponential time complexity

---

### Q36. `zip()` and `enumerate()` 🟡

**Definition:**
- `zip()`: Combines multiple iterables element-wise into tuples
- `enumerate()`: Adds counter/index to iterable elements

**Why it matters:**
Essential for iterating over multiple sequences simultaneously or accessing both index and value.

**Code Example:**
```python
# zip() - Combining iterables
names = ["Alice", "Bob", "Charlie"]
ages = [25, 30, 35]
cities = ["NYC", "LA", "Chicago"]

# Basic zip
for name, age in zip(names, ages):
    print(f"{name} is {age} years old")

# Zip multiple iterables
for name, age, city in zip(names, ages, cities):
    print(f"{name}, {age}, {city}")

# Zip to create dictionary
person_dict = dict(zip(names, ages))
print(person_dict)  # {'Alice': 25, 'Bob': 30, 'Charlie': 35}

# zip() stops at shortest iterable
short_list = [1, 2]
long_list = [10, 20, 30, 40]
print(list(zip(short_list, long_list)))  # [(1, 10), (2, 20)]

# enumerate() - Index and value
fruits = ["apple", "banana", "cherry"]

# Basic enumerate
for index, fruit in enumerate(fruits):
    print(f"{index}: {fruit}")

# Start from custom index
for index, fruit in enumerate(fruits, start=1):
    print(f"{index}. {fruit}")

# Enumerate with unpacking
data = [("a", 1), ("b", 2), ("c", 3)]
for idx, (letter, number) in enumerate(data):
    print(f"Index {idx}: {letter} = {number}")

# Practical use cases
# 1. Finding indices matching condition
numbers = [1, 3, 5, 7, 5, 9]
indices_of_5 = [i for i, n in enumerate(numbers) if n == 5]
print(indices_of_5)  # [2, 4]

# 2. Parallel iteration with index
matrix = [[1, 2], [3, 4], [5, 6]]
for row_idx, row in enumerate(matrix):
    for col_idx, val in enumerate(row):
        print(f"matrix[{row_idx}][{col_idx}] = {val}")
```

**Key Takeaway:**
`zip()` combines iterables efficiently, stops at shortest. `enumerate()` provides index-value pairs. Both are memory-efficient iterators.

**⚡ Interviewer Expects:**
- Show practical use cases for both
- Know `zip_longest()` from `itertools` for padding shorter iterables
- Know `enumerate(iterable, start=1)` for 1-based indexing

**🔍 Follow-up Questions:**
1. What happens when `zip()` receives iterables of different lengths?
2. How do you unzip a list of tuples?
3. What is `itertools.zip_longest()` and when would you use it?

**⚠️ Common Mistakes:**
- Forgetting that `zip()` stops at the shortest iterable — use `zip_longest` if you need all elements
- Using `range(len(lst))` with indexing instead of `enumerate(lst)`
- Forgetting that `zip()` returns an iterator — wrap in `list()` if you need to reuse it

**🧠 Edge Cases / Pitfalls:**
- `list(zip(*matrix))` transposes a 2D matrix — elegant use of `zip` with unpacking
- `dict(zip(keys, values))` creates a dict from two lists
- `enumerate` with `start` parameter: `enumerate(lst, start=1)` for 1-based numbering

---

### Q37. `any()` and `all()` 🟡

**Definition:**
- `any()`: Returns True if at least one element is True
- `all()`: Returns True if all elements are True

**Code Example:**
```python
# any() - at least one True
numbers = [0, 1, 2, 3]
print(any(numbers))  # True (1, 2, 3 are truthy)
print(any([0, 0, 0]))  # False (all falsy)
print(any([]))  # False (empty)

# all() - all True
print(all([1, 2, 3]))  # True
print(all([1, 0, 3]))  # False (0 is falsy)
print(all([]))  # True (empty - vacuous truth)

# Practical examples
ages = [25, 30, 18, 22]
print(all(age >= 18 for age in ages))  # True

scores = [85, 92, 78, 95]
print(any(score > 90 for score in scores))  # True

# Check if string has digits
text = "hello123"
print(any(c.isdigit() for c in text))  # True

# Validate all emails
emails = ["a@b.com", "invalid", "c@d.com"]
print(all("@" in email for email in emails))  # False
```

**Key Takeaway:**
Use `any()` for "or" logic, `all()` for "and" logic. Work with iterables and generators.

**⚡ Interviewer Expects:**
- Know the short-circuit behavior of both functions
- Show use with generator expressions for efficiency
- Know edge cases: `any([])` is `False`, `all([])` is `True`

**🔍 Follow-up Questions:**
1. What does `all([])` return and why?
2. How do `any()` and `all()` short-circuit?
3. How would you use `any()` to check if any element in a list satisfies a condition?

**⚠️ Common Mistakes:**
- Forgetting that `all([])` returns `True` (vacuous truth) — empty sequence has no False elements
- Not using generator expressions: `any([expensive(x) for x in lst])` evaluates ALL — use `any(expensive(x) for x in lst)`
- Confusing `any(lst)` (checks truthiness) with `any(x > 0 for x in lst)` (checks condition)

**🧠 Edge Cases / Pitfalls:**
- `any()` short-circuits on first `True` — stops evaluating remaining elements
- `all()` short-circuits on first `False` — stops evaluating remaining elements
- `any([0, 0, 0])` is `False`; `any([0, 0, 1])` is `True` — checks truthiness, not just booleans

---

**Definition:**
Extract portions of lists using `[start:stop:step]` syntax.

**Code Example:**
```python
numbers = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]

# Basic slicing
print(numbers[2:5])    # [2, 3, 4]
print(numbers[:5])     # [0, 1, 2, 3, 4]
print(numbers[5:])     # [5, 6, 7, 8, 9]
print(numbers[:])      # [0, 1, 2, 3, 4, 5, 6, 7, 8, 9] (copy)

# Negative indices
print(numbers[-3:])    # [7, 8, 9]
print(numbers[:-3])    # [0, 1, 2, 3, 4, 5, 6]
print(numbers[-5:-2])  # [5, 6, 7]

# Step parameter
print(numbers[::2])    # [0, 2, 4, 6, 8] (every 2nd)
print(numbers[1::2])   # [1, 3, 5, 7, 9] (odds)
print(numbers[::3])    # [0, 3, 6, 9] (every 3rd)

# Reverse
print(numbers[::-1])   # [9, 8, 7, 6, 5, 4, 3, 2, 1, 0]
print(numbers[::-2])   # [9, 7, 5, 3, 1]

# Assignment
numbers[2:5] = [20, 30, 40]
print(numbers)

# Delete
del numbers[2:5]
print(numbers)

# Copy list
original = [1, 2, 3]
copy = original[:]  # Shallow copy
```

**Key Takeaway:**
Slicing syntax: `[start:stop:step]`. Negative indices count from end. `[::-1]` reverses.

**⚡ Interviewer Expects:**
- Know that slicing creates a **shallow copy** — modifying the slice doesn't affect the original.
- Know `arr[:]` as the idiomatic way to copy a list.
- Know `step=-1` for reversal and `step=2` for every-other-element patterns.

**🔍 Follow-up Questions:**
1. What is the difference between `arr[:]` and `arr.copy()`?
2. How does negative step work in slicing?
3. What happens when `start > stop` with a positive step?

**⚠️ Common Mistakes:**
- Assuming slice assignment `arr[1:3] = [x]` replaces with same length — it can change list size.
- Forgetting that `arr[::-1]` creates a new list — use `arr.reverse()` for in-place reversal.
- Using `arr[len(arr)-1]` instead of `arr[-1]`.

**🧠 Edge Cases / Pitfalls:**
- Out-of-bounds slicing doesn't raise an error: `arr[100:200]` returns `[]`.
- `arr[::0]` raises `ValueError: slice step cannot be zero`.
- Slicing a string returns a string, not a list of characters.

---

### Q39. Namespace and Scope 🟡

**Definition:**
Namespace is a mapping of names to objects. Scope determines where a variable can be accessed.

**Code Example:**
```python
# LEGB Rule: Local, Enclosing, Global, Built-in
x = "global x"

def outer():
    x = "enclosing x"
    
    def inner():
        x = "local x"
        print(f"Inner: {x}")  # local x
    
    inner()
    print(f"Outer: {x}")  # enclosing x

outer()
print(f"Global: {x}")  # global x

# global keyword
count = 0

def increment():
    global count
    count += 1

increment()
print(count)  # 1

# nonlocal keyword
def outer():
    x = 10
    
    def inner():
        nonlocal x
        x = 20
    
    inner()
    print(x)  # 20

outer()

# Namespaces
import sys
print(dir())  # Local namespace
print(dir(sys))  # Module namespace
print(dir(__builtins__))  # Built-in namespace
```

**Key Takeaway:**
LEGB rule determines scope resolution. Use `global` for module-level, `nonlocal` for enclosing scope.

**⚡ Interviewer Expects:**
- Know LEGB by heart: Local → Enclosing → Global → Built-in.
- Know the difference between `global` (module scope) and `nonlocal` (enclosing function scope).
- Know that closures capture variables by reference, not by value.

**🔍 Follow-up Questions:**
1. What is a closure and how does it relate to scope?
2. What is the difference between `global` and `nonlocal`?
3. What happens if you read a variable before assigning it in the same scope?

**⚠️ Common Mistakes:**
- Using `global` when `nonlocal` is needed (nested functions).
- Assuming a variable is global when it's been assigned locally — causes `UnboundLocalError`.
- Forgetting that list/dict mutations don't need `global` — only reassignment does.

**🧠 Edge Cases / Pitfalls:**
- `x = x + 1` inside a function without `global x` raises `UnboundLocalError` even if `x` exists globally.
- Late binding closures: `lambda: i` in a loop captures the final value of `i`, not the value at creation time.
- Built-in shadowing: naming a variable `list`, `dict`, or `id` shadows the built-in.

---

### Q40. `__str__` vs `__repr__` 🟡

**Definition:**
- `__str__`: Human-readable string representation (for users)
- `__repr__`: Unambiguous string representation (for developers)

**Code Example:**
```python
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    
    def __str__(self):
        return f"{self.name}, {self.age} years old"
    
    def __repr__(self):
        return f"Person('{self.name}', {self.age})"

person = Person("Alice", 25)

print(str(person))   # Alice, 25 years old
print(repr(person))  # Person('Alice', 25)
print(person)        # Alice, 25 years old (uses __str__)

# In lists, repr is used
people = [person]
print(people)  # [Person('Alice', 25)]

# If only __repr__ defined
class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y
    
    def __repr__(self):
        return f"Point({self.x}, {self.y})"

p = Point(10, 20)
print(p)  # Point(10, 20)
print(str(p))  # Point(10, 20) (falls back to __repr__)
```

**Key Takeaway:**
`__str__` for readability, `__repr__` for debugging. Always define `__repr__`. `str()` falls back to `__repr__`.

**⚡ Interviewer Expects:**
- Know that `repr()` should ideally return a string that can recreate the object: `eval(repr(obj)) == obj`.
- Know that inside containers (lists, dicts), Python uses `__repr__`, not `__str__`.
- Know that `f"{obj!r}"` forces `repr()` and `f"{obj!s}"` forces `str()`.

**🔍 Follow-up Questions:**
1. What does `repr()` return if `__repr__` is not defined?
2. When would you define `__str__` but not `__repr__`?
3. How does `__repr__` behave inside a list vs when printed directly?

**⚠️ Common Mistakes:**
- Defining only `__str__` — `repr()` falls back to the default `<ClassName object at 0x...>`.
- Making `__repr__` return the same as `__str__` — defeats the purpose of having both.
- Forgetting that `logging` uses `repr()` by default, not `str()`.

**🧠 Edge Cases / Pitfalls:**
- `print(obj)` calls `__str__`; `print([obj])` calls `__repr__` on the object inside the list.
- `__repr__` should never raise an exception — it's used in error messages and debugging.
- For dataclasses, `@dataclass` auto-generates `__repr__` but not `__str__`.

---

### Q41. JSON Operations 🟡

**Definition:**
JSON (JavaScript Object Notation) is a lightweight data interchange format. Python's `json` module handles JSON serialization and deserialization.

**Why it matters:**
Essential for working with APIs, configuration files, and data exchange between systems.

**Code Example:**
```python
import json

# Python objects to JSON (Serialization/Encoding)
data = {
    "name": "Alice",
    "age": 25,
    "city": "NYC",
    "hobbies": ["reading", "coding"],
    "active": True
}

# Convert to JSON string
json_string = json.dumps(data)
print(json_string)  # {"name": "Alice", "age": 25, ...}

# Pretty print with indentation
json_pretty = json.dumps(data, indent=2)
print(json_pretty)

# Write to file
with open('data.json', 'w') as f:
    json.dump(data, f, indent=2)

# JSON to Python object (Deserialization/Decoding)
json_str = '{"name": "Bob", "age": 30, "city": "LA"}'
python_obj = json.loads(json_str)
print(python_obj["name"])  # Bob

# Read from file
with open('data.json', 'r') as f:
    data_from_file = json.load(f)

# Custom serialization
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

person = Person("Charlie", 35)

# Method 1: Using default parameter
def serialize_person(obj):
    if isinstance(obj, Person):
        return {"name": obj.name, "age": obj.age}
    raise TypeError(f"Object of type {type(obj)} is not JSON serializable")

json_str = json.dumps(person, default=serialize_person)
print(json_str)

# Method 2: Custom encoder
class PersonEncoder(json.JSONEncoder):
    def default(self, obj):
        if isinstance(obj, Person):
            return {"name": obj.name, "age": obj.age}
        return super().default(obj)

json_str = json.dumps(person, cls=PersonEncoder)

# Common operations
# 1. Nested JSON
nested = {
    "user": {
        "profile": {"name": "Alice", "age": 25},
        "settings": {"theme": "dark", "notifications": True}
    }
}
print(nested["user"]["profile"]["name"])

# 2. JSON arrays
users = [
    {"name": "Alice", "age": 25},
    {"name": "Bob", "age": 30}
]
json_array = json.dumps(users)

# 3. Handle special types
data_with_date = {
    "timestamp": "2024-01-01T12:00:00",
    "value": 42
}
```

**Key Takeaway:**
`dumps()`/`dump()` for serialization, `loads()`/`load()` for deserialization. Use `indent` for readability, `default` for custom objects.

**⚡ Interviewer Expects:**
- Know the four functions: `json.dumps` (to string), `json.dump` (to file), `json.loads` (from string), `json.load` (from file).
- Know JSON type mapping: Python `dict`→object, `list`→array, `str`→string, `int/float`→number, `True/False`→true/false, `None`→null.
- Know that `datetime`, `set`, and custom objects are NOT JSON serializable by default.

**🔍 Follow-up Questions:**
1. How do you serialize a `datetime` object to JSON?
2. What is the difference between `json.dumps` and `pickle.dumps`?
3. How would you handle circular references in JSON serialization?

**⚠️ Common Mistakes:**
- Using `json.loads` on a file object instead of `json.load` — `loads` expects a string.
- Forgetting that JSON keys must be strings — Python dicts with integer keys will be converted.
- Not handling `json.JSONDecodeError` when parsing untrusted JSON input.

**🧠 Edge Cases / Pitfalls:**
- `json.dumps(float('inf'))` raises `ValueError` by default — use `allow_nan=False` to catch it.
- JSON doesn't support `tuple` — it becomes a list after round-trip serialization.
- `sort_keys=True` in `json.dumps` ensures deterministic output for hashing/comparison.

---

### Q42. Virtual Environment 🟡

**Definition:**
Isolated Python environments with independent packages and dependencies.

**Why it matters:**
Prevents dependency conflicts, enables project-specific package versions.

**Code Example:**
```bash
# Create virtual environment
python -m venv myenv

# Activate (Windows)
myenv\Scripts\activate

# Activate (Linux/Mac)
source myenv/bin/activate

# Install packages
pip install requests numpy

# List installed packages
pip list
pip freeze > requirements.txt

# Install from requirements
pip install -r requirements.txt

# Deactivate
deactivate
```

**Using venv in Python:**
```python
# Check if in virtual environment
import sys
print(sys.prefix)  # Shows venv path if active

# Check Python version
print(sys.version)

# Check site-packages location
import site
print(site.getsitepackages())
```

**Best Practices:**
```bash
# .gitignore
myenv/
venv/
env/
*.pyc
__pycache__/

# Always use requirements.txt
pip freeze > requirements.txt

# Use venv per project
project1/venv/
project2/venv/
```

**Key Takeaway:**
Always use virtual environments for projects. Use `venv` module, activate before installing packages, track dependencies in `requirements.txt`.

**⚡ Interviewer Expects:**
- Know `venv` (built-in) vs `virtualenv` (third-party) vs `conda` (data science).
- Know `pip freeze > requirements.txt` and `pip install -r requirements.txt`.
- Know modern tools: `poetry`, `pipenv`, `pyproject.toml` for dependency management.

**🔍 Follow-up Questions:**
1. What is the difference between `venv` and `conda`?
2. How do you pin exact dependency versions for reproducible builds?
3. What is `pyproject.toml` and how does it differ from `requirements.txt`?

**⚠️ Common Mistakes:**
- Committing the `venv/` folder to git — always add it to `.gitignore`.
- Using `pip freeze` which includes all transitive dependencies — use `pip-compile` for cleaner files.
- Not specifying version constraints — `requests` without `==2.28.0` can break on updates.

**🧠 Edge Cases / Pitfalls:**
- `pip freeze` includes the venv's own packages — run it only with the venv activated.
- Different Python versions: `python3.11 -m venv env` creates a venv with Python 3.11 specifically.
- `requirements.txt` vs `requirements-dev.txt` — separate production and development dependencies.

---

### Q43. `*` and `/` in Function Parameters 🟡

**Definition:**
- `*`: Forces all parameters after it to be keyword-only
- `/`: Forces all parameters before it to be positional-only (Python 3.8+)

**Code Example:**
```python
# Keyword-only parameters (after *)
def greet(name, *, greeting="Hello", punctuation="!"):
    return f"{greeting} {name}{punctuation}"

print(greet("Alice"))  # Hello Alice!
print(greet("Bob", greeting="Hi"))  # Hi Bob!
# greet("Charlie", "Hey")  # Error: greeting must be keyword

# Positional-only parameters (before /)
def divide(a, b, /):
    return a / b

print(divide(10, 2))  # 5.0
# divide(a=10, b=2)  # Error: positional-only

# Combined
def func(pos_only, /, standard, *, kw_only):
    print(f"{pos_only}, {standard}, {kw_only}")

func(1, 2, kw_only=3)  # OK
func(1, standard=2, kw_only=3)  # OK
# func(pos_only=1, standard=2, kw_only=3)  # Error

# Practical example
def create_user(user_id, /, username, *, email, password):
    """
    user_id: must be positional
    username: can be positional or keyword
    email, password: must be keyword
    """
    return {
        'id': user_id,
        'username': username,
        'email': email,
        'password': password
    }

user = create_user(123, "alice", email="a@b.com", password="secret")
```

**Key Takeaway:**
Use `*` for keyword-only params (better readability), `/` for positional-only params (API clarity).

**⚡ Interviewer Expects:**
- Know that `*` in a function signature (not `*args`) forces all following params to be keyword-only.
- Know that `/` (Python 3.8+) forces all preceding params to be positional-only.
- Know the practical use: `def f(a, b, /, *, c, d)` — `a,b` positional-only, `c,d` keyword-only.

**🔍 Follow-up Questions:**
1. What is the difference between `*args` and a bare `*` in a function signature?
2. Why would you use positional-only parameters (`/`) in a public API?
3. How do keyword-only parameters improve function call readability?

**⚠️ Common Mistakes:**
- Confusing `*args` (variadic positional) with `*` (keyword-only separator).
- Forgetting that `/` was only added in Python 3.8 — not available in older versions.
- Placing `*` after `/` without any parameters between them — valid but unusual.

**🧠 Edge Cases / Pitfalls:**
- `def f(a, /, a)` is a `SyntaxError` — can't reuse parameter name.
- Positional-only params can't be passed as keyword args: `f(a=1)` raises `TypeError`.
- Built-in functions like `len()` use positional-only params — that's why `len(obj=x)` fails.

---

### Q45. asyncio and Coroutines 🟡

**Definition:**
Asynchronous programming framework for concurrent code using `async`/`await`.

**Why it matters:**
Enables efficient I/O-bound operations, concurrent task execution without threading overhead.

**Code Example:**
```python
import asyncio
import time

# Basic coroutine
async def say_hello():
    print("Hello")
    await asyncio.sleep(1)
    print("World")

# Run coroutine
asyncio.run(say_hello())

# Multiple concurrent tasks
async def fetch_data(id, delay):
    print(f"Fetching {id}...")
    await asyncio.sleep(delay)
    print(f"Fetched {id}")
    return f"Data {id}"

async def main():
    # Sequential (slow)
    await fetch_data(1, 1)
    await fetch_data(2, 1)
    # Takes 2 seconds
    
    # Concurrent (fast)
    task1 = asyncio.create_task(fetch_data(1, 1))
    task2 = asyncio.create_task(fetch_data(2, 1))
    await task1
    await task2
    # Takes 1 second

asyncio.run(main())

# Gather multiple tasks
async def main_gather():
    results = await asyncio.gather(
        fetch_data(1, 1),
        fetch_data(2, 1),
        fetch_data(3, 1)
    )
    print(results)  # ['Data 1', 'Data 2', 'Data 3']

asyncio.run(main_gather())

# Timeout
async def slow_operation():
    await asyncio.sleep(5)
    return "Done"

async def with_timeout():
    try:
        result = await asyncio.wait_for(slow_operation(), timeout=2)
    except asyncio.TimeoutError:
        print("Operation timed out!")

asyncio.run(with_timeout())

# async for
async def async_range(n):
    for i in range(n):
        await asyncio.sleep(0.1)
        yield i

async def main_async_for():
    async for num in async_range(5):
        print(num)

asyncio.run(main_async_for())
```

**Key Takeaway:**
Use `async def` for coroutines, `await` to pause, `asyncio.run()` to execute. Great for I/O-bound concurrency.

**⚡ Interviewer Expects:**
- Know that `asyncio` is single-threaded cooperative multitasking — NOT parallel execution.
- Know `asyncio.gather()` for running multiple coroutines concurrently.
- Know the difference: `asyncio` (I/O-bound) vs `threading` (I/O-bound, GIL) vs `multiprocessing` (CPU-bound).
- Know that `await` can only be used inside `async def` functions.

**🔍 Follow-up Questions:**
1. What is the difference between `asyncio.gather()` and `asyncio.wait()`?
2. How does `asyncio` achieve concurrency without threads?
3. When would you use `asyncio` vs `threading` vs `multiprocessing`?

**⚠️ Common Mistakes:**
- Calling a coroutine without `await` — it returns a coroutine object, not the result.
- Using blocking I/O (e.g., `requests.get`) inside an async function — blocks the event loop.
- Mixing `asyncio` with `threading` without proper synchronization (`asyncio.Lock`).

**🧠 Edge Cases / Pitfalls:**
- `asyncio.run()` creates a new event loop — don't call it inside an already-running loop (use `await` instead).
- CPU-bound tasks in `asyncio` block the event loop — use `loop.run_in_executor()` with a thread/process pool.
- `async for` and `async with` require `__aiter__`/`__aenter__` — not all objects support them.

---

### Q44. Collections Module 🟡

**Definition:**
The `collections` module provides specialized container datatypes beyond the built-in dict, list, set, and tuple.

**Why it matters:**
Offers efficient, purpose-built data structures for common programming patterns.

**Code Example:**
```python
from collections import Counter, defaultdict, OrderedDict, deque, namedtuple

# Counter - Count hashable objects
text = "hello world"
char_count = Counter(text)
print(char_count)  # Counter({'l': 3, 'o': 2, ...})
print(char_count.most_common(3))  # [('l', 3), ('o', 2), (' ', 1)]

# Update counter
char_count.update("hello")
print(char_count['l'])  # 6

# Subtract
char_count.subtract("world")

# defaultdict - Dictionary with default values
word_lengths = defaultdict(int)
for word in ["hello", "world", "python"]:
    word_lengths[word] += len(word)
print(word_lengths)  # defaultdict(<class 'int'>, {'hello': 5, ...})

# List as default
d = defaultdict(list)
d['fruits'].append('apple')
d['fruits'].append('banana')
print(d)  # defaultdict(<class 'list'>, {'fruits': ['apple', 'banana']})

# OrderedDict - Maintains insertion order (pre-Python 3.7)
od = OrderedDict()
od['a'] = 1
od['b'] = 2
od['c'] = 3
print(od)  # OrderedDict([('a', 1), ('b', 2), ('c', 3)])

# Move to end
od.move_to_end('a')
print(od)  # OrderedDict([('b', 2), ('c', 3), ('a', 1)])

# popitem(last=False) removes first item
first_item = od.popitem(last=False)

# deque - Double-ended queue (efficient append/pop from both ends)
queue = deque([1, 2, 3])
queue.append(4)      # Right end
queue.appendleft(0)  # Left end
print(queue)  # deque([0, 1, 2, 3, 4])

queue.pop()       # Remove from right
queue.popleft()   # Remove from left
print(queue)  # deque([1, 2, 3])

# Rotate
queue.rotate(1)  # Right rotation
queue.rotate(-1) # Left rotation

# Bounded deque (useful for recent items)
recent = deque(maxlen=3)
for i in range(5):
    recent.append(i)
print(recent)  # deque([2, 3, 4], maxlen=3)

# namedtuple - Lightweight object classes
Person = namedtuple('Person', ['name', 'age', 'city'])
alice = Person(name="Alice", age=25, city="NYC")
print(alice.name)  # Alice
print(alice.age)   # 25

# Unpack
name, age, city = alice

# Convert to dict
alice_dict = alice._asdict()

# Replace fields
bob = alice._replace(name="Bob")
print(bob)  # Person(name='Bob', age=25, city='NYC')

# ChainMap - Group multiple dicts
from collections import ChainMap
defaults = {'theme': 'dark', 'language': 'en'}
user_prefs = {'theme': 'light'}
combined = ChainMap(user_prefs, defaults)
print(combined['theme'])     # 'light' (user pref)
print(combined['language'])  # 'en' (default)
```

**Key Takeaway:**
`Counter` for counting, `defaultdict` for auto-initializing dicts, `deque` for efficient queues, `namedtuple` for lightweight objects.

**⚡ Interviewer Expects:**
- Know `Counter.most_common(n)` for top-N frequency problems.
- Know `deque` is O(1) for both ends vs `list` which is O(n) for `pop(0)`.
- Know `defaultdict(list)` for grouping and `defaultdict(int)` for counting.
- Know `namedtuple` as a memory-efficient alternative to a class with only data.

**🔍 Follow-up Questions:**
1. What is the difference between `Counter` subtraction and `Counter.subtract()`?
2. When would you use `OrderedDict` in Python 3.7+?
3. How does `deque(maxlen=n)` work and what is it useful for?

**⚠️ Common Mistakes:**
- Using `dict` instead of `defaultdict` and getting `KeyError` on missing keys.
- Forgetting that `Counter` arithmetic drops zero/negative counts with `+` but not with `subtract()`.
- Using `list` as a queue with `pop(0)` — O(n); use `deque.popleft()` — O(1).

**🧠 Edge Cases / Pitfalls:**
- `Counter('abc') - Counter('ab')` gives `Counter({'c': 1})` — negative counts are dropped.
- `namedtuple` is immutable — use `_replace()` to create a modified copy.
- `deque(maxlen=n)` automatically discards oldest items when full — useful for sliding windows.

---


---

## ADVANCED LEVEL QUESTIONS

### Q46. Metaclasses 🔴

**Definition:**
Metaclasses are classes of classes that define how classes behave. A class is an instance of a metaclass.

**Why it matters:**
Advanced topic for frameworks and libraries. Controls class creation behavior.

**Code Example:**
```python
# Everything in Python is an object, including classes
class MyClass:
    pass

print(type(MyClass))  # <class 'type'>
print(type(MyClass()))  # <class '__main__.MyClass'>

# Custom metaclass
class Meta(type):
    def __new__(cls, name, bases, dct):
        print(f"Creating class {name}")
        # Add a class attribute automatically
        dct['created_by'] = 'Meta'
        return super().__new__(cls, name, bases, dct)
    
    def __call__(cls, *args, **kwargs):
        print(f"Creating instance of {cls.__name__}")
        return super().__call__(*args, **kwargs)

class MyClass(metaclass=Meta):
    pass

obj = MyClass()  # Prints: Creating instance of MyClass
print(obj.created_by)  # Meta

# Singleton using metaclass
class Singleton(type):
    _instances = {}
    
    def __call__(cls, *args, **kwargs):
        if cls not in cls._instances:
            cls._instances[cls] = super().__call__(*args, **kwargs)
        return cls._instances[cls]

class Database(metaclass=Singleton):
    pass

db1 = Database()
db2 = Database()
print(db1 is db2)  # True
```

**Key Takeaway:**
Metaclasses control class creation. Use `type` as base. Rarely needed in application code.

**⚡ Interviewer Expects:**
- Know that `type` is the default metaclass — `type(MyClass)` returns `<class 'type'>`.
- Know the three arguments to `type()`: `type(name, bases, dict)` creates a class dynamically.
- Know real-world uses: ORMs (Django models), API frameworks, enforcing coding standards.
- Know that `__init_subclass__` and `__class_getitem__` are simpler alternatives to metaclasses.

**🔍 Follow-up Questions:**
1. What is the difference between a metaclass and a class decorator?
2. How does Django use metaclasses for its ORM models?
3. What is `__init_subclass__` and when would you use it instead of a metaclass?

**⚠️ Common Mistakes:**
- Using metaclasses when a class decorator or `__init_subclass__` would suffice.
- Metaclass conflicts: if two base classes have different metaclasses, Python raises `TypeError`.
- Forgetting that `__new__` in a metaclass receives the class being created, not an instance.

**🧠 Edge Cases / Pitfalls:**
- Metaclass `__new__` vs `__init__`: `__new__` creates the class object, `__init__` initializes it.
- `ABCMeta` is a metaclass — that's why `class MyABC(ABC)` works without explicit `metaclass=ABCMeta`.
- Metaclass resolution: Python uses the "most derived" metaclass — can cause conflicts in multiple inheritance.

---

### Q47. Descriptors 🔴

**Definition:**
Objects that define how attribute access is handled via `__get__`, `__set__`, `__delete__` methods.

**Code Example:**
```python
# Descriptor protocol
class Validator:
    def __init__(self, min_value=None, max_value=None):
        self.min_value = min_value
        self.max_value = max_value
    
    def __set_name__(self, owner, name):
        self.name = f"_{name}"
    
    def __get__(self, obj, objtype=None):
        if obj is None:
            return self
        return getattr(obj, self.name)
    
    def __set__(self, obj, value):
        if self.min_value is not None and value < self.min_value:
            raise ValueError(f"Value must be >= {self.min_value}")
        if self.max_value is not None and value > self.max_value:
            raise ValueError(f"Value must be <= {self.max_value}")
        setattr(obj, self.name, value)

class Person:
    age = Validator(min_value=0, max_value=120)
    
    def __init__(self, age):
        self.age = age

p = Person(25)
print(p.age)  # 25
# p.age = -5  # ValueError
# p.age = 150  # ValueError

# property is a descriptor
class Temperature:
    def __init__(self, celsius):
        self._celsius = celsius
    
    @property
    def celsius(self):
        return self._celsius
    
    @celsius.setter
    def celsius(self, value):
        if value < -273.15:
            raise ValueError("Below absolute zero")
        self._celsius = value
```

**Key Takeaway:**
Descriptors manage attribute access. `@property` uses descriptors. Advanced but powerful.

**⚡ Interviewer Expects:**
- Know the three descriptor methods: `__get__`, `__set__`, `__delete__`.
- Know that `@property` is implemented as a descriptor internally.
- Know data descriptors (define `__set__`) vs non-data descriptors (only `__get__`).

**🔍 Follow-up Questions:**
1. What is the difference between a data descriptor and a non-data descriptor?
2. How does `@property` use the descriptor protocol internally?
3. When would you write a custom descriptor instead of using `@property`?

**⚠️ Common Mistakes:**
- Defining a descriptor on an instance instead of the class — descriptors must be class-level attributes.
- Forgetting that non-data descriptors can be overridden by instance `__dict__` entries.
- Not implementing `__set_name__` (Python 3.6+) to auto-capture the attribute name.

**🧠 Edge Cases / Pitfalls:**
- `__get__` receives `None` as `obj` when accessed from the class (not an instance).
- Data descriptors take priority over instance `__dict__`; non-data descriptors don't.
- `functools.cached_property` is a non-data descriptor — that's why it can be overridden.

---

### Q48. Abstract Base Classes 🔴

**Definition:**
Classes that cannot be instantiated and require subclasses to implement specific methods.

**Code Example:**
```python
from abc import ABC, abstractmethod

class Shape(ABC):
    @abstractmethod
    def area(self):
        pass
    
    @abstractmethod
    def perimeter(self):
        pass
    
    def description(self):
        return f"Shape with area {self.area()}"

# Cannot instantiate
# shape = Shape()  # TypeError

class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height
    
    def area(self):
        return self.width * self.height
    
    def perimeter(self):
        return 2 * (self.width + self.height)

rect = Rectangle(5, 3)
print(rect.area())  # 15
print(rect.description())  # Shape with area 15

# Check if abstract
from abc import ABCMeta
print(isinstance(Shape, ABCMeta))  # True
```

**Key Takeaway:**
Use ABC for interfaces and contracts. Subclasses must implement abstract methods.

**⚡ Interviewer Expects:**
- Know that `ABC` is syntactic sugar for `class MyABC(metaclass=ABCMeta)`.
- Know that `@abstractmethod` prevents instantiation of the abstract class.
- Know that Python has no `interface` keyword — ABC is the closest equivalent.
- Know `@abstractproperty` is deprecated — use `@property` + `@abstractmethod` together.

**🔍 Follow-up Questions:**
1. What happens if a subclass doesn't implement all abstract methods?
2. How do you create an abstract property in Python?
3. What is the difference between an abstract class and a mixin?

**⚠️ Common Mistakes:**
- Trying to instantiate an abstract class directly — raises `TypeError`.
- Forgetting that a subclass must implement ALL abstract methods, not just some.
- Using `ABCMeta` directly when `ABC` base class is simpler and cleaner.

**🧠 Edge Cases / Pitfalls:**
- A class can inherit from ABC without any abstract methods — it's then a concrete class.
- `isinstance(obj, MyABC)` works even if `MyABC` is abstract — checks the type hierarchy.
- `__abstractmethods__` is a frozenset on the class — you can inspect which methods are abstract.

---

### Q49. Method Resolution Order (MRO) 🔴

**Definition:**
Order in which Python searches for methods in class hierarchy, especially with multiple inheritance.

**Code Example:**
```python
class A:
    def method(self):
        print("A")

class B(A):
    def method(self):
        print("B")

class C(A):
    def method(self):
        print("C")

class D(B, C):
    pass

obj = D()
obj.method()  # B

# View MRO
print(D.mro())
# [D, B, C, A, object]

# C3 Linearization algorithm
print(D.__mro__)

# Diamond problem
class Base:
    def method(self):
        print("Base")

class Left(Base):
    def method(self):
        print("Left")
        super().method()

class Right(Base):
    def method(self):
        print("Right")
        super().method()

class Child(Left, Right):
    def method(self):
        print("Child")
        super().method()

c = Child()
c.method()
# Child -> Left -> Right -> Base
```

**Key Takeaway:**
MRO uses C3 linearization. Check with `.mro()`. Use `super()` for cooperative inheritance.

**⚡ Interviewer Expects:**
- Know C3 linearization algorithm: left-to-right depth-first, respecting local precedence.
- Know that `super()` follows MRO — it doesn't always call the direct parent.
- Know that inconsistent MRO raises `TypeError` at class definition time.

**🔍 Follow-up Questions:**
1. What is the diamond problem and how does Python solve it?
2. Why does `super()` not always call the direct parent class?
3. What does `D.__mro__` return for a diamond inheritance hierarchy?

**⚠️ Common Mistakes:**
- Assuming `super()` always calls the direct parent — it calls the next class in MRO.
- Not using `super()` in all classes in a cooperative inheritance chain — breaks the chain.
- Creating an inconsistent MRO (e.g., `class C(A, B)` where `B` inherits from `A`) — raises `TypeError`.

**🧠 Edge Cases / Pitfalls:**
- `super()` with no arguments (Python 3) uses `__class__` cell — don't use `super(ClassName, self)` unless needed.
- MRO is computed at class creation time, not at method call time.
- `object` is always last in MRO — every class ultimately inherits from `object`.

---

### Q50. Type Hints and Annotations 🔴

**Definition:**
Optional type information for function parameters and return values (Python 3.5+).

**Code Example:**
```python
from typing import List, Dict, Tuple, Optional, Union, Callable

# Basic type hints
def greet(name: str) -> str:
    return f"Hello, {name}"

def add(a: int, b: int) -> int:
    return a + b

# Collections
def process_items(items: List[int]) -> Dict[str, int]:
    return {"count": len(items), "sum": sum(items)}

# Multiple types
def parse_value(value: Union[int, str]) -> int:
    return int(value)

# Optional (can be None)
def find_user(user_id: int) -> Optional[str]:
    users = {1: "Alice", 2: "Bob"}
    return users.get(user_id)

# Tuple
def get_coordinates() -> Tuple[int, int]:
    return (10, 20)

# Callable
def apply_function(func: Callable[[int, int], int], a: int, b: int) -> int:
    return func(a, b)

# Type aliases
Vector = List[float]
def scale(vector: Vector, scalar: float) -> Vector:
    return [x * scalar for x in vector]

# Generic types
from typing import TypeVar, Generic

T = TypeVar('T')

class Stack(Generic[T]):
    def __init__(self):
        self.items: List[T] = []
    
    def push(self, item: T) -> None:
        self.items.append(item)
    
    def pop(self) -> T:
        return self.items.pop()

# Type checking (use mypy)
# mypy script.py
```

**Key Takeaway:**
Type hints improve code readability and enable static type checking. Use `mypy` for verification.

**⚡ Interviewer Expects:**
- Know that type hints are NOT enforced at runtime — they're for static analysis tools.
- Know Python 3.10+ syntax: `int | str` instead of `Union[int, str]`, `X | None` instead of `Optional[X]`.
- Know `TypeVar` for generic functions and `Protocol` for structural subtyping.

**🔍 Follow-up Questions:**
1. Are type hints enforced at runtime in Python?
2. What is the difference between `Optional[X]` and `X | None`?
3. What is `Protocol` and how does it differ from ABC?

**⚠️ Common Mistakes:**
- Thinking type hints prevent runtime errors — they don't; use `mypy` or `pyright` for static checking.
- Using `List[int]` instead of `list[int]` in Python 3.9+ — the built-in generics are preferred.
- Forgetting `from __future__ import annotations` for forward references in older Python versions.

**🧠 Edge Cases / Pitfalls:**
- `typing.get_type_hints(func)` evaluates string annotations — useful for runtime inspection.
- `TypedDict` for typed dictionaries — useful for JSON-like structures.
- `Final` annotation prevents reassignment — useful for constants.

---

### Q51. Context Manager Protocol 🔴

**Definition:**
Advanced context manager implementation using `__enter__` and `__exit__` methods for custom resource management.

**Why it matters:**
Essential for creating custom context managers beyond `with open()` - database connections, locks, network resources.

**Code Example:**
```python
# Class-based Context Manager
class DatabaseConnection:
    def __init__(self, db_name):
        self.db_name = db_name
        self.connection = None
    
    def __enter__(self):
        print(f"Connecting to {self.db_name}...")
        # Simulate connection
        self.connection = f"Connection to {self.db_name}"
        return self.connection
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        print(f"Closing connection to {self.db_name}...")
        self.connection = None
        
        # Handle exceptions
        if exc_type is not None:
            print(f"Exception occurred: {exc_val}")
            # Return True to suppress exception
            # return True
        return False

# Usage
with DatabaseConnection("mydb") as conn:
    print(f"Using {conn}")
    # Exception handling demonstration
    # raise ValueError("Test error")

print("Connection closed automatically")

# Context Manager with contextlib
from contextlib import contextmanager

@contextmanager
def file_manager(filename, mode):
    """Custom file context manager"""
    print(f"Opening {filename} in {mode} mode")
    f = open(filename, mode)
    try:
        yield f
    finally:
        print(f"Closing {filename}")
        f.close()

# Usage
with file_manager('test.txt', 'w') as f:
    f.write("Hello, World!")

# Advanced: Multiple context managers
class TransactionManager:
    def __init__(self, db_connection):
        self.db = db_connection
        self.transaction_id = None
    
    def __enter__(self):
        print("Starting transaction...")
        self.transaction_id = "TXN-12345"
        return self.transaction_id
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        if exc_type is None:
            print(f"Committing transaction {self.transaction_id}")
            # commit logic here
        else:
            print(f"Rolling back transaction {self.transaction_id}")
            # rollback logic here
        return False

# Nested context managers
with DatabaseConnection("mydb") as conn:
    with TransactionManager(conn) as txn:
        print(f"Transaction {txn} on {conn}")
        # Perform database operations

# Using multiple contexts in one line
with DatabaseConnection("db1") as conn1, DatabaseConnection("db2") as conn2:
    print(f"Connected to {conn1} and {conn2}")

# Suppressing specific exceptions
class SuppressError:
    def __enter__(self):
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        if exc_type == ValueError:
            print("Suppressing ValueError")
            return True  # Suppress the exception
        return False

with SuppressError():
    raise ValueError("This won't crash")

print("Continues after suppressed error")

# Real-world example: Timing code execution
import time
from contextlib import contextmanager

@contextmanager
def timer(label="Operation"):
    start = time.time()
    try:
        yield
    finally:
        end = time.time()
        print(f"{label}: {end - start:.4f} seconds")

with timer("Database Query"):
    time.sleep(0.5)  # Simulate query

with timer("File Processing"):
    time.sleep(0.3)  # Simulate processing
```

**Key Takeaway:**
Implement `__enter__`/`__exit__` for class-based managers or use `@contextmanager` decorator. Handle cleanup in `__exit__`, return True to suppress exceptions.

**⚡ Interviewer Expects:**
- Know that `__exit__` receives `(exc_type, exc_val, exc_tb)` — return `True` to suppress the exception.
- Know `contextlib.contextmanager` as the simpler alternative to class-based managers.
- Know `contextlib.suppress(ExceptionType)` for ignoring specific exceptions.
- Know `contextlib.ExitStack` for managing a dynamic number of context managers.

**🔍 Follow-up Questions:**
1. What does returning `True` from `__exit__` do?
2. How does `@contextmanager` use `yield` to split setup and teardown?
3. What is `contextlib.ExitStack` and when would you use it?

**⚠️ Common Mistakes:**
- Returning `None` (implicitly) from `__exit__` when you want to suppress an exception — must return `True`.
- Forgetting that `__exit__` is called even when an exception occurs — that's the whole point.
- Not handling the case where `exc_type` is `None` (no exception) in `__exit__`.

**🧠 Edge Cases / Pitfalls:**
- If `__enter__` raises, `__exit__` is NOT called — only called if `__enter__` succeeded.
- `@contextmanager`: code before `yield` is `__enter__`, code after `yield` is `__exit__`.
- Nested `with` statements: `with A() as a, B() as b:` is equivalent to nested `with` blocks.

---

### Q52. `__slots__` 🔴

**Definition:**
Explicitly declare instance attributes to reduce memory usage and prevent dynamic attribute creation.

**Code Example:**
```python
# Without __slots__ (uses __dict__)
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

p1 = Person("Alice", 25)
print(p1.__dict__)  # {'name': 'Alice', 'age': 25}
p1.email = "alice@example.com"  # Can add new attributes

# With __slots__
class PersonSlots:
    __slots__ = ['name', 'age']
    
    def __init__(self, name, age):
        self.name = name
        self.age = age

p2 = PersonSlots("Bob", 30)
# print(p2.__dict__)  # AttributeError: no __dict__
# p2.email = "bob@example.com"  # AttributeError

# Memory comparison
import sys
print(sys.getsizeof(p1.__dict__))  # ~120 bytes
print(sys.getsizeof(p2))  # ~64 bytes

# __slots__ with inheritance
class Employee(PersonSlots):
    __slots__ = ['employee_id']
    
    def __init__(self, name, age, emp_id):
        super().__init__(name, age)
        self.employee_id = emp_id
```

**Key Takeaway:**
Use `__slots__` for memory optimization with many instances. Prevents dynamic attributes.

**⚡ Interviewer Expects:**
- Know that `__slots__` replaces the per-instance `__dict__` with a fixed-size array — saves ~40-50% memory.
- Know that `__slots__` prevents adding arbitrary attributes at runtime.
- Know that `__slots__` doesn't work well with multiple inheritance unless all classes define it.

**🔍 Follow-up Questions:**
1. How much memory does `__slots__` save compared to `__dict__`?
2. What are the limitations of `__slots__`?
3. Can you use `__slots__` with inheritance?

**⚠️ Common Mistakes:**
- Forgetting that `__slots__` in a subclass doesn't prevent `__dict__` if the parent doesn't use `__slots__`.
- Using `__slots__` with `__weakref__` — must explicitly include `'__weakref__'` in slots.
- Assuming `__slots__` improves attribute access speed significantly — the main benefit is memory.

**🧠 Edge Cases / Pitfalls:**
- If a parent class has `__dict__`, the subclass will too, even with `__slots__`.
- `__slots__` with `default_factory` doesn't work — use `__post_init__` in dataclasses instead.
- Pickling with `__slots__` requires implementing `__getstate__` and `__setstate__`.

---

### Q53. Weak References 🔴

**Definition:**
References that don't prevent garbage collection of the referenced object.

**Code Example:**
```python
import weakref
import gc

class MyClass:
    def __init__(self, name):
        self.name = name
    
    def __repr__(self):
        return f"MyClass({self.name})"

# Strong reference
obj = MyClass("test")
print(obj)  # MyClass(test)

# Weak reference
weak = weakref.ref(obj)
print(weak())  # MyClass(test)

# After deleting strong reference
del obj
gc.collect()
print(weak())  # None (object was garbage collected)

# WeakValueDictionary
cache = weakref.WeakValueDictionary()
obj = MyClass("cached")
cache['key'] = obj
print(cache['key'])  # MyClass(cached)

del obj
gc.collect()
print('key' in cache)  # False

# Practical use: caching
class DataManager:
    def __init__(self):
        self.cache = weakref.WeakValueDictionary()
    
    def get_data(self, key):
        if key in self.cache:
            return self.cache[key]
        data = self.load_data(key)  # Expensive operation
        self.cache[key] = data
        return data
    
    def load_data(self, key):
        return MyClass(f"data_{key}")
```

**Key Takeaway:**
Weak references allow garbage collection. Use for caches and breaking circular references.

**⚡ Interviewer Expects:**
- Know that a weak reference doesn't prevent garbage collection — the object can be collected even if a weak ref exists.
- Know `weakref.WeakValueDictionary` for caches where values can be GC'd.
- Know the use case: breaking circular references that prevent GC.

**🔍 Follow-up Questions:**
1. What is the difference between a strong reference and a weak reference?
2. When would you use `WeakValueDictionary` vs a regular dict?
3. How do weak references help with circular reference memory leaks?

**⚠️ Common Mistakes:**
- Calling `weak_ref()` without checking if it returns `None` — the object may have been GC'd.
- Using weak references for objects that should stay alive — they'll be unexpectedly collected.
- Forgetting that not all objects support weak references — basic types like `int`, `str` don't.

**🧠 Edge Cases / Pitfalls:**
- `weakref.ref(obj)` returns a callable — call it to get the object or `None` if collected.
- `weakref.finalize(obj, callback)` runs `callback` when `obj` is GC'd — useful for cleanup.
- Weak references to bound methods don't work directly — use `weakref.WeakMethod`.

---

### Q54. Python Optimization 🔴

**Definition:**
Techniques to improve Python code performance.

**Code Example:**
```python
import time

# 1. Use built-ins (faster than loops)
# Slow
result = []
for i in range(1000000):
    result.append(i * 2)

# Fast
result = [i * 2 for i in range(1000000)]

# Fastest
result = list(map(lambda x: x * 2, range(1000000)))

# 2. Use local variables (faster lookup)
import math

# Slow
def calculate_slow():
    result = 0
    for i in range(100000):
        result += math.sqrt(i)
    return result

# Fast (cache in local)
def calculate_fast():
    result = 0
    sqrt = math.sqrt  # Local reference
    for i in range(100000):
        result += sqrt(i)
    return result

# 3. Use generators for large datasets
# Memory intensive
def get_numbers():
    return [i for i in range(1000000)]

# Memory efficient
def get_numbers_gen():
    return (i for i in range(1000000))

# 4. String concatenation
# Slow (creates many intermediate strings)
s = ""
for i in range(10000):
    s += str(i)

# Fast (single allocation)
s = "".join(str(i) for i in range(10000))

# 5. Use sets for membership testing
# Slow (O(n))
items = list(range(10000))
1000 in items

# Fast (O(1))
items = set(range(10000))
1000 in items

# 6. Profile code
import cProfile
cProfile.run('calculate_slow()')

# 7. Use __slots__ for many instances
class Point:
    __slots__ = ['x', 'y']
    def __init__(self, x, y):
        self.x = x
        self.y = y
```

**Key Takeaway:**
Use built-ins, list comprehensions, generators, sets, local variables, and profiling for optimization.

**⚡ Interviewer Expects:**
- Know to profile FIRST (`cProfile`, `timeit`) before optimizing — don't guess bottlenecks.
- Know that `''.join(list)` is O(n) vs string concatenation in a loop which is O(n²).
- Know `set` for O(1) membership testing vs `list` O(n).
- Know `lru_cache` / `functools.cache` for memoization.

**🔍 Follow-up Questions:**
1. How would you profile a Python function to find the bottleneck?
2. Why is string concatenation in a loop O(n²)?
3. What is the difference between `cProfile` and `timeit`?

**⚠️ Common Mistakes:**
- Optimizing without profiling — premature optimization wastes time.
- Using `list` for membership testing in a hot loop — use `set` or `frozenset`.
- Not using `local = global_func` trick inside tight loops — global lookups are slower.

**🧠 Edge Cases / Pitfalls:**
- `timeit` disables garbage collection by default — results may differ in production.
- `lru_cache` on a method causes memory leaks — the cache holds a reference to `self`.
- NumPy vectorization is orders of magnitude faster than Python loops for numerical work.

---

### Q55. Circular Imports 🔴

**Definition:**
When two or more modules import each other, causing import errors.

**Code Example:**
```python
# module_a.py
from module_b import func_b

def func_a():
    print("Function A")
    func_b()

# module_b.py
from module_a import func_a  # Circular import!

def func_b():
    print("Function B")
    func_a()

# This causes: ImportError

# Solution 1: Restructure code
# shared.py
def func_shared():
    print("Shared")

# module_a.py
from shared import func_shared

# Solution 2: Import inside function
# module_a.py
def func_a():
    from module_b import func_b  # Import when needed
    func_b()

# Solution 3: Import module, not function
# module_a.py
import module_b

def func_a():
    module_b.func_b()

# Solution 4: Reorganize into single module or package
```

**Key Takeaway:**
Avoid circular imports by restructuring, importing inside functions, or importing modules instead of objects.

**⚡ Interviewer Expects:**
- Know the root cause: Python executes module code on import — circular imports cause partial module state.
- Know the three solutions: restructure (best), lazy import inside function, import module not name.
- Know that `TYPE_CHECKING` guard allows type hints without runtime circular imports.

**🔍 Follow-up Questions:**
1. Why do circular imports cause `ImportError` or `AttributeError`?
2. How does `from __future__ import annotations` help with circular imports in type hints?
3. What is the `TYPE_CHECKING` pattern and when do you use it?

**⚠️ Common Mistakes:**
- Using `from module import name` in circular imports — fails because the name may not exist yet.
- Not recognizing that `import module` (not `from module import`) often works in circular cases.
- Ignoring the root cause — circular imports usually indicate poor module design.

**🧠 Edge Cases / Pitfalls:**
- `TYPE_CHECKING` is `False` at runtime — imports inside it are only for type checkers.
- `importlib.import_module()` inside a function defers the import to call time.
- Circular imports in `__init__.py` are especially tricky — restructure the package.

---

### Q56. Context Variables 🔴

**Definition:**
Thread-safe storage for context-local state (Python 3.7+).

**Code Example:**
```python
from contextvars import ContextVar
import asyncio

# Create context variable
request_id = ContextVar('request_id', default=None)

async def process_request(req_id):
    request_id.set(req_id)
    await task1()
    await task2()

async def task1():
    print(f"Task1 processing request: {request_id.get()}")

async def task2():
    print(f"Task2 processing request: {request_id.get()}")

async def main():
    await asyncio.gather(
        process_request("REQ-001"),
        process_request("REQ-002")
    )

asyncio.run(main())
# Each coroutine sees its own request_id

# Use in web frameworks
user_context = ContextVar('user')

def get_current_user():
    return user_context.get()

def set_current_user(user):
    user_context.set(user)
```

**Key Takeaway:**
Context variables provide async-safe context isolation. Better than thread-local for async code.

**⚡ Interviewer Expects:**
- Know that `threading.local()` is NOT safe for `asyncio` — multiple coroutines share the same thread.
- Know `ContextVar` is the correct solution for per-coroutine state in async code.
- Know that `contextvars` is used by web frameworks (FastAPI, Starlette) for request-scoped state.

**🔍 Follow-up Questions:**
1. Why is `threading.local()` not safe for asyncio?
2. How does `ContextVar.set()` return a `Token` and what is it used for?
3. How do web frameworks use `ContextVar` for request-scoped data?

**⚠️ Common Mistakes:**
- Using `threading.local()` in async code — all coroutines on the same thread share the same value.
- Forgetting to call `var.set()` before `var.get()` — returns the default value silently.
- Not using `token = var.set(value)` + `var.reset(token)` for temporary context changes.

**🧠 Edge Cases / Pitfalls:**
- `asyncio.create_task()` copies the current context — child tasks inherit parent's context values.
- `contextvars.copy_context()` creates a snapshot — useful for running code in a specific context.
- `ContextVar` with no default raises `LookupError` on `get()` if not set.

---

### Q57. Data Classes 🔴

**Definition:**
Decorator to automatically generate special methods for classes holding data (Python 3.7+).

**Code Example:**
```python
from dataclasses import dataclass, field
from typing import List

# Without dataclass
class PersonOld:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    
    def __repr__(self):
        return f"Person(name={self.name}, age={self.age})"
    
    def __eq__(self, other):
        return self.name == other.name and self.age == other.age

# With dataclass
@dataclass
class Person:
    name: str
    age: int
    email: str = "unknown"  # Default value

p1 = Person("Alice", 25)
p2 = Person("Alice", 25)
print(p1)  # Person(name='Alice', age=25, email='unknown')
print(p1 == p2)  # True

# Advanced features
@dataclass(frozen=True)  # Immutable
class Point:
    x: int
    y: int

# p = Point(1, 2)
# p.x = 10  # FrozenInstanceError

@dataclass(order=True)  # Enable comparison
class Student:
    name: str
    grade: float = field(compare=True)
    age: int = field(compare=False)

s1 = Student("Alice", 95.0, 20)
s2 = Student("Bob", 90.0, 22)
print(s1 > s2)  # True (compares grade)

# Post-init processing
@dataclass
class Rectangle:
    width: float
    height: float
    area: float = field(init=False)
    
    def __post_init__(self):
        self.area = self.width * self.height

r = Rectangle(5, 3)
print(r.area)  # 15

# Default factory
@dataclass
class Team:
    name: str
    members: List[str] = field(default_factory=list)

t = Team("Alpha")
t.members.append("Alice")
```

**Key Takeaway:**
Use `@dataclass` for classes that primarily hold data. Auto-generates `__init__`, `__repr__`, `__eq__`.

**⚡ Interviewer Expects:**
- Know `@dataclass(frozen=True)` for immutable dataclasses (hashable, usable as dict keys).
- Know `field(default_factory=list)` to avoid the mutable default argument pitfall.
- Know `__post_init__` for validation and computed fields.
- Know `@dataclass` vs `namedtuple` vs `TypedDict` — when to use each.

**🔍 Follow-up Questions:**
1. What is the difference between `@dataclass(frozen=True)` and a regular dataclass?
2. Why do you need `field(default_factory=list)` instead of `field(default=[])`?
3. How does `@dataclass` compare to `namedtuple` and `TypedDict`?

**⚠️ Common Mistakes:**
- Using `field(default=[])` — raises `ValueError`; mutable defaults must use `default_factory`.
- Forgetting that `@dataclass` doesn't generate `__hash__` by default if `__eq__` is defined.
- Using `@dataclass` for classes with complex behavior — it's for data containers, not logic.

**🧠 Edge Cases / Pitfalls:**
- `frozen=True` makes the class hashable — required for use as dict keys or set members.
- `@dataclass(order=True)` generates comparison methods based on field order.
- `field(init=False)` excludes a field from `__init__` — set it in `__post_init__`.

---

### Q58. f-strings vs format() 🔴

**Definition:**
Different string formatting methods in Python.

**Code Example:**
```python
name = "Alice"
age = 25

# 1. Old style (%)
s1 = "Name: %s, Age: %d" % (name, age)

# 2. str.format()
s2 = "Name: {}, Age: {}".format(name, age)
s3 = "Name: {0}, Age: {1}".format(name, age)
s4 = "Name: {n}, Age: {a}".format(n=name, a=age)

# 3. f-strings (Python 3.6+, fastest)
s5 = f"Name: {name}, Age: {age}"

# Expressions in f-strings
print(f"Next year: {age + 1}")
print(f"Uppercase: {name.upper()}")

# Format specifications
price = 49.99
print(f"Price: ${price:.2f}")  # $49.99
print(f"Hex: {255:x}")  # ff
print(f"Binary: {10:b}")  # 1010

# Alignment
print(f"{'left':<10}|")   # left      |
print(f"{'right':>10}|")  # right|
print(f"{'center':^10}|") #  center  |

# Date formatting
from datetime import datetime
now = datetime.now()
print(f"Date: {now:%Y-%m-%d %H:%M:%S}")

# Debugging (Python 3.8+)
x = 10
y = 20
print(f"{x=}, {y=}")  # x=10, y=20

# Performance comparison
import timeit
print(timeit.timeit('f"{name} {age}"', globals=globals()))
print(timeit.timeit('"Name: {}, Age: {}".format(name, age)', globals=globals()))
# f-strings are fastest
```

**Key Takeaway:**
Use f-strings (fastest, most readable). Supports expressions, formatting, and debugging.

**⚡ Interviewer Expects:**
- Know that f-strings are evaluated at runtime — they're not templates.
- Know format spec mini-language: `:.2f`, `:>10`, `:,`, `:b`, `:x`.
- Know Python 3.8+ `f"{var=}"` for debugging (prints `var=value`).
- Know that f-strings are faster than `%` and `.format()` due to direct evaluation.

**🔍 Follow-up Questions:**
1. Can you use f-strings for multi-line strings?
2. What is the `=` specifier in f-strings (Python 3.8+)?
3. How do you include a literal brace `{` or `}` in an f-string?

**⚠️ Common Mistakes:**
- Using `%` formatting — outdated and error-prone with argument count mismatches.
- Forgetting that f-strings evaluate expressions — `f"{func()}"` calls `func()` every time.
- Not knowing `{{` and `}}` for literal braces in f-strings.

**🧠 Edge Cases / Pitfalls:**
- f-strings can't contain backslashes inside the expression: `f"{'\n'.join(lst)}"` is a `SyntaxError` in Python < 3.12.
- f-strings with walrus operator: `f"{(n := len(s))} chars"` — assigns and uses in one expression.
- `f"{obj!r}"` forces `repr()`, `f"{obj!s}"` forces `str()`, `f"{obj!a}"` forces `ascii()`.

---

### Q59. EAFP vs LBYL 🔴

**Definition:**
- **EAFP**: Easier to Ask for Forgiveness than Permission (try-except)
- **LBYL**: Look Before You Leap (if-else checks)

**Code Example:**
```python
# LBYL - Check before action
d = {'key': 'value'}

# LBYL style
if 'key' in d:
    value = d['key']
else:
    value = None

# EAFP - Try and handle exception
try:
    value = d['key']
except KeyError:
    value = None

# File operations
# LBYL
import os
if os.path.exists('file.txt'):
    with open('file.txt', 'r') as f:
        content = f.read()
else:
    content = None

# EAFP (Pythonic)
try:
    with open('file.txt', 'r') as f:
        content = f.read()
except FileNotFoundError:
    content = None

# Attribute access
class Person:
    def __init__(self, name):
        self.name = name

person = Person("Alice")

# LBYL
if hasattr(person, 'age'):
    age = person.age
else:
    age = 0

# EAFP (Better for duck typing)
try:
    age = person.age
except AttributeError:
    age = 0

# Or use getattr
age = getattr(person, 'age', 0)

# Performance: EAFP is faster when exceptions are rare
import timeit

d = {'a': 1}

lbyl = """
if 'a' in d:
    x = d['a']
"""

eafp = """
try:
    x = d['a']
except KeyError:
    pass
"""

print(timeit.timeit(lbyl, globals=globals()))  # Slower
print(timeit.timeit(eafp, globals=globals()))  # Faster
```

**Key Takeaway:**
Python prefers EAFP (Pythonic). Use try-except instead of checking conditions. Faster when exceptions are rare.

**⚡ Interviewer Expects:**
- Know that EAFP is the Pythonic style — Python's duck typing encourages it.
- Know that EAFP is faster when the "happy path" is common (no exception overhead).
- Know that LBYL is better when the check is cheap and the operation is expensive.

**🔍 Follow-up Questions:**
1. When would LBYL be preferred over EAFP?
2. What is the performance difference between EAFP and LBYL?
3. How does duck typing relate to EAFP?

**⚠️ Common Mistakes:**
- Using bare `except:` instead of `except SpecificException:` — catches everything including `KeyboardInterrupt`.
- Using EAFP for control flow (using exceptions as `goto`) — exceptions should be exceptional.
- Not catching the right exception type — `except Exception` is too broad.

**🧠 Edge Cases / Pitfalls:**
- EAFP with race conditions: `os.path.exists()` + `open()` has a TOCTOU race; EAFP (`try: open()`) is safer.
- Exception overhead: raising an exception is expensive — LBYL is faster when exceptions are frequent.
- `contextlib.suppress(KeyError)` is a clean EAFP pattern for ignoring specific exceptions.

---

### Q60. Python Design Patterns 🔴

**Definition:**
Common solutions to recurring software design problems.

**Code Example:**
```python
# 1. Singleton
class Singleton:
    _instance = None
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

# 2. Factory
class AnimalFactory:
    @staticmethod
    def create_animal(animal_type):
        if animal_type == "dog":
            return Dog()
        elif animal_type == "cat":
            return Cat()
        raise ValueError(f"Unknown animal: {animal_type}")

# 3. Observer
class Subject:
    def __init__(self):
        self._observers = []
    
    def attach(self, observer):
        self._observers.append(observer)
    
    def notify(self, message):
        for observer in self._observers:
            observer.update(message)

class Observer:
    def update(self, message):
        print(f"Received: {message}")

# 4. Strategy
class SortStrategy:
    def sort(self, data):
        pass

class QuickSort(SortStrategy):
    def sort(self, data):
        return sorted(data)  # Quick sort logic

class Context:
    def __init__(self, strategy):
        self.strategy = strategy
    
    def execute(self, data):
        return self.strategy.sort(data)

# 5. Decorator Pattern
class Coffee:
    def cost(self):
        return 5

class MilkDecorator:
    def __init__(self, coffee):
        self.coffee = coffee
    
    def cost(self):
        return self.coffee.cost() + 2

coffee = Coffee()
milk_coffee = MilkDecorator(coffee)
print(milk_coffee.cost())  # 7

# 6. Builder
class Pizza:
    def __init__(self):
        self.size = None
        self.cheese = False
        self.pepperoni = False
    
    def __str__(self):
        return f"Pizza(size={self.size}, cheese={self.cheese}, pepperoni={self.pepperoni})"

class PizzaBuilder:
    def __init__(self):
        self.pizza = Pizza()
    
    def set_size(self, size):
        self.pizza.size = size
        return self
    
    def add_cheese(self):
        self.pizza.cheese = True
        return self
    
    def add_pepperoni(self):
        self.pizza.pepperoni = True
        return self
    
    def build(self):
        return self.pizza

pizza = PizzaBuilder().set_size("large").add_cheese().add_pepperoni().build()
print(pizza)
```

**Key Takeaway:**
Design patterns solve common problems. Know Singleton, Factory, Observer, Strategy, Decorator, Builder for interviews.

**⚡ Interviewer Expects:**
- Know the three categories: Creational, Structural, Behavioral.
- Know Python-specific implementations — Python's first-class functions make many patterns simpler.
- Know SOLID principles and how they relate to design patterns.
- Be able to identify which pattern to use given a problem description.

**🔍 Follow-up Questions:**
1. What is the difference between Strategy and State patterns?
2. How does Python's first-class functions simplify the Strategy pattern?
3. What SOLID principle does the Observer pattern support?

**⚠️ Common Mistakes:**
- Over-engineering with patterns — not every problem needs a pattern.
- Implementing Singleton without thread safety — use `threading.Lock` with double-checked locking.
- Confusing Decorator pattern with Python's `@decorator` syntax — they're related but different.

**🧠 Edge Cases / Pitfalls:**
- Singleton in multiprocessing: each process has its own memory — Singleton doesn't work across processes.
- Factory vs Abstract Factory: Factory creates one product type; Abstract Factory creates families of products.
- Observer memory leaks: observers hold references to subjects — use weak references to avoid leaks.

---


---

## 📊 Key Comparison Tables

### Data Types Comparison

| Type | Mutable | Ordered | Duplicates | Syntax | Use Case |
|------|---------|---------|------------|--------|----------|
| **List** | Yes | Yes | Yes | `[1,2,3]` | Dynamic collections |
| **Tuple** | No | Yes | Yes | `(1,2,3)` | Fixed data, dict keys |
| **Set** | Yes | No | No | `{1,2,3}` | Unique items, fast lookup |
| **Dict** | Yes | Yes (3.7+) | Keys: No | `{'a':1}` | Key-value pairs |
| **String** | No | Yes | Yes | `"abc"` | Text data |

### Memory and Performance

| Operation | List | Tuple | Set | Dict |
|-----------|------|-------|-----|------|
| **Access by index** | O(1) | O(1) | N/A | N/A |
| **Search** | O(n) | O(n) | O(1) | O(1) |
| **Insert/Delete** | O(n) | N/A | O(1) | O(1) |
| **Memory** | High | Low | Medium | High |

---

## 🎯 Top 15 Most Asked Questions

1. **🟢 List vs Tuple** - Most common data structure question
2. **🟢 Mutable vs Immutable** - Fundamental concept
3. **🟡 Decorators** - Advanced but very popular
4. **🟡 Generators and Yield** - Memory efficiency
5. **🟢 *args and **kwargs** - Function parameters
6. **🟡 GIL (Global Interpreter Lock)** - Concurrency
7. **🟢 Exception Handling** - Error management
8. **🟡 List Comprehension** - Pythonic code
9. **🟢 Lambda Functions** - Functional programming
10. **🟡 Shallow vs Deep Copy** - Object copying
11. **🟡 Multithreading vs Multiprocessing** - Concurrency
12. **🟢 `is` vs `==`** - Identity vs equality
13. **🟡 Context Managers** - Resource management
14. **🟡 Map, Filter, Reduce** - Functional tools
15. **🔴 Metaclasses** - Advanced OOP

---

## 📝 Python Syntax Cheat Sheet

### Common Patterns
```python
# List comprehension
squares = [x**2 for x in range(10)]
evens = [x for x in range(10) if x % 2 == 0]

# Dictionary comprehension
square_dict = {x: x**2 for x in range(5)}

# Lambda functions
add = lambda x, y: x + y
sorted_list = sorted(data, key=lambda x: x['age'])

# Map, Filter, Reduce
numbers = [1, 2, 3, 4, 5]
squared = list(map(lambda x: x**2, numbers))
evens = list(filter(lambda x: x % 2 == 0, numbers))

from functools import reduce
total = reduce(lambda x, y: x + y, numbers)

# Context managers
with open('file.txt', 'r') as f:
    content = f.read()

# Multiple assignment
a, b = 10, 20
a, b = b, a  # Swap

# Unpacking
first, *rest = [1, 2, 3, 4, 5]  # first=1, rest=[2,3,4,5]

# Enumerate
for idx, val in enumerate(['a', 'b', 'c']):
    print(idx, val)

# Zip
for x, y in zip([1, 2, 3], ['a', 'b', 'c']):
    print(x, y)
```

---

## 💡 Interview Tips

### Preparation Strategy
- **Week 1**: Basics (Q1-Q20) + Practice coding
- **Week 2**: Intermediate (Q21-Q35) + OOP concepts
- **Week 3**: Advanced (Q36-Q50) + Design patterns
- **Week 4**: Real projects + Mock interviews

### Common Mistakes to Avoid
❌ Not understanding mutability (list default arguments)
❌ Confusing `is` and `==`
❌ Not using list comprehensions (writing verbose loops)
❌ Ignoring exception handling
❌ Not knowing when to use generators

### Interview Success Tips
✅ Write Pythonic code (use idioms)
✅ Explain time and space complexity
✅ Handle edge cases
✅ Use appropriate data structures
✅ Know standard library modules

---

[⬆️ Back to Table of Contents](#-table-of-contents)

**Good luck with your Python interviews! 🐍🚀**