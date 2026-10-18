import json

NOTEBOOK_PATH = r"C:\Users\rahma\Downloads\Interview-prep\junaid-interview-prep\DSA\Top_50_Coding_Questions.ipynb"

with open(NOTEBOOK_PATH, "r", encoding="utf-8") as f:
    notebook = json.load(f)

def build_lines(takeaway, ie, fq, cm, ec):
    lines = ["\n", "\n", "---\n", "\n", f"**\U0001f511 Key Takeaway:** {takeaway}\n", "\n", "**\u26a1 Interviewer Expects:**\n"]
    for b in ie: lines.append(f"- {b}\n")
    lines += ["\n", "**\U0001f50d Follow-up Questions:**\n"]
    for i, q in enumerate(fq, 1): lines.append(f"{i}. {q}\n")
    lines += ["\n", "**\u26a0\ufe0f Common Mistakes:**\n"]
    for m in cm: lines.append(f"- {m}\n")
    lines += ["\n", "**\U0001f9e0 Edge Cases / Pitfalls:**\n"]
    for i, e in enumerate(ec): lines.append(f"- {e}\n" if i < len(ec)-1 else f"- {e}")
    return lines

print("Script loaded OK")
