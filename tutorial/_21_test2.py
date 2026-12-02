
print("STEP 1: Importing libraries...", flush=True)

import torch
print("PyTorch imported:", torch.__version__, flush=True)

from transformers import AutoTokenizer
print("Transformers imported successfully", flush=True)

print("STEP 2: Loading tokenizer...", flush=True)

tokenizer = AutoTokenizer.from_pretrained(
    "valhalla/t5-small-qg-hl",
    force_download=False
)

print("STEP 3: Tokenizer loaded!", flush=True)

text = "Python was developed by Guido van Rossum."

inputs = tokenizer(text, return_tensors="pt")

print("STEP 4: Tokenization successful!", flush=True)

print(inputs, flush=True)
