
from pathlib import Path
import torch
from transformers import AutoModelForCausalLM, AutoTokenizer
from peft import PeftModel
HERE = Path(__file__).resolve().parent
BASE = "HuggingFaceTB/SmolLM2-135M-Instruct"
ADAPTER = HERE / "acme-policy-adapter"

tok = AutoTokenizer.from_pretrained(BASE)
if tok.pad_token is None:
    tok.pad_token = tok.eos_token
model = PeftModel.from_pretrained(AutoModelForCausalLM.from_pretrained(BASE), ADAPTER)

def answer(question, max_new_tokens=96):
    """Answer one Acme policy question with the trained adapter."""
    msgs = [{"role": "system", "content": "You are the warm, friendly Acme Snacks support "
            "assistant. Always answer with **Answer:**, **Policy:**, then **Source:**."},
            {"role": "user", "content": question}]
    prompt = tok.apply_chat_template(msgs, tokenize=False, add_generation_prompt=True)
    ids = tok(prompt, return_tensors="pt")
    with torch.no_grad():
        out = model.generate(**ids, do_sample=False, max_new_tokens=max_new_tokens,
                             pad_token_id=tok.pad_token_id, eos_token_id=tok.eos_token_id)
    return tok.decode(out[0][ids["input_ids"].shape[1]:], skip_special_tokens=True).strip()

print("Acme Snacks policy Q&A bot — type a question, 'quit' to exit.")
while True:
    q = input("You: ").strip()
    if q.lower() in {"quit", "exit", "q"}:
        break
    print("AcmeBot:", answer(q))
