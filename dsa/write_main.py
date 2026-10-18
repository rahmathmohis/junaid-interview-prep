import json

# The complete list of problems to add
PROBLEMS = [
    (2, "The mathematical approach (modulo + integer division) reverses digits in O(1) space, while the string approach is simpler but uses O(n) space. Both are O(n) time where n = number of digits.",
     ["Know both the string-based and mathematical (modulo) approaches", "Correctly handle negative numbers by preserving the sign", "Handle trailing zeros that become leading zeros after reversal (e.g., 100 -> 1)"],
     ["How would you check if a number is a palindrome without converting to string?", "What happens if the reversed number overflows a 32-bit integer? (LeetCode 7 variant)", "Can you reverse only the digits between two given positions in a number?"],
     ["Forgetting to handle negative numbers - the sign must be preserved separately", "Not handling numbers ending in 0 (e.g., 100 reverses to 1, not 001)", "Using string slicing [::-1] without considering the sign character"],
     ["n = 0 -> should return 0", "Negative numbers like -12345 -> should return -54321", "Numbers with trailing zeros like 100 -> should return 1 (not 001)"]),
]

# Write the main script
script_lines = [
    "# -*- coding: utf-8 -*-",
    "import json",
    "",
    'NOTEBOOK_PATH = r"C:\\Users\\rahma\\Downloads\\Interview-prep\\junaid-interview-prep\\dsa\\Top_50_Coding_Questions.ipynb"',
    "",
    'with open(NOTEBOOK_PATH, "r", encoding="utf-8") as f:',
    "    notebook = json.load(f)",
    "",
    "cells = notebook['cells']",
    "",
    "def build_lines(takeaway, ie, fq, cm, ec):",
    "    KT = chr(0x1F511)",
    "    IE = chr(0x26A1)",
    "    FQ = chr(0x1F50D)",
    "    CM = chr(0x26A0) + chr(0xFE0F)",
    "    EC = chr(0x1F9E0)",
    "    lines = [chr(10), chr(10), '---' + chr(10), chr(10),",
    "             '**' + KT + ' Key Takeaway:** ' + takeaway + chr(10),",
    "             chr(10), '**' + IE + ' Interviewer Expects:**' + chr(10)]",
    "    for b in ie: lines.append('- ' + b + chr(10))",
    "    lines += [chr(10), '**' + FQ + ' Follow-up Questions:**' + chr(10)]",
    "    for i, q in enumerate(fq, 1): lines.append(str(i) + '. ' + q + chr(10))",
    "    lines += [chr(10), '**' + CM + ' Common Mistakes:**' + chr(10)]",
    "    for m in cm: lines.append('- ' + m + chr(10))",
    "    lines += [chr(10), '**' + EC + ' Edge Cases / Pitfalls:**' + chr(10)]",
    "    for i, e in enumerate(ec):",
    "        lines.append('- ' + e + (chr(10) if i < len(ec)-1 else ''))",
    "    return lines",
    "",
]

# Add the PROBLEMS list
script_lines.append("PROBLEMS = " + json.dumps(PROBLEMS, ensure_ascii=False, indent=4))
script_lines.append("")

# Add the processing code
script_lines.extend([
    "modified = 0",
    "for cell_idx, takeaway, ie, fq, cm, ec in PROBLEMS:",
    "    cell = cells[cell_idx]",
    "    assert cell['cell_type'] == 'markdown', f'Cell {cell_idx} is not markdown!'",
    "    new_lines = build_lines(takeaway, ie, fq, cm, ec)",
    "    if cell['source'] and not cell['source'][-1].endswith(chr(10)):",
    "        cell['source'][-1] = cell['source'][-1] + chr(10)",
    "    cell['source'].extend(new_lines)",
    "    modified += 1",
    "    print(f'Modified cell {cell_idx}')",
    "",
    "print(f'Total cells modified: {modified}')",
    "",
    'with open(NOTEBOOK_PATH, "w", encoding="utf-8") as f:',
    "    json.dump(notebook, f, ensure_ascii=False, indent=2)",
    "",
    'print("Notebook saved!")',
])

with open(r"C:\Users\rahma\Downloads\Interview-prep\junaid-interview-prep\dsa\process_notebook.py", "w", encoding="utf-8") as f:
    f.write("\n".join(script_lines))
print("Script written with", len(PROBLEMS), "problems")
