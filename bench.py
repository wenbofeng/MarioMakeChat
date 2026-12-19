import time
from llama_cpp import Llama

model_path = "models/1.5b_q4_k_m.gguf"

def run(flash, kv):
    kw = dict(model_path=model_path, n_ctx=1024, n_threads=4, n_batch=512, verbose=False)
    if flash:
        kw["flash_attn"] = True
    if kv:
        kw["type_k"] = 8
        kw["type_v"] = 8
    llm = Llama(**kw)
    t0 = time.time()
    out = llm("用三句话解释什么是微积分", max_tokens=128)
    dt = time.time() - t0
    toks = out["usage"]["completion_tokens"]
    print(f"flash={flash} kv={kv} -> {toks/dt:.2f} tok/s")

run(False, False)
run(True, False)
run(True, True)