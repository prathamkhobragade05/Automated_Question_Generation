
import torch
from transformers import AutoTokenizer, AutoModelForSeq2SeqLM

model_name = "valhalla/t5-small-qg-hl"

print("STEP 1: Loading tokenizer...", flush=True)

tokenizer = AutoTokenizer.from_pretrained(model_name)

print("STEP 2: Loading T5 model...", flush=True)

model = AutoModelForSeq2SeqLM.from_pretrained(model_name)

print("STEP 3: T5 model loaded successfully!", flush=True)

context = "Python was developed by <hl>Guido van Rossum<hl> in 1991."

inputs = tokenizer(context, return_tensors="pt")

print("STEP 4: Generating question...", flush=True)

with torch.no_grad():
    outputs = model.generate(
        **inputs,
        max_length=64,
        num_beams=4
    )

question = tokenizer.decode(
    outputs[0],
    skip_special_tokens=True
)

print("\nGenerated Question:", question)
