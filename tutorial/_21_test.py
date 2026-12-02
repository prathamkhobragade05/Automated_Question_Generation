
from transformers import AutoTokenizer

model_name = "valhalla/t5-small-qg-hl"

print("Starting tokenizer download...")

tokenizer = AutoTokenizer.from_pretrained(model_name)

print("Tokenizer loaded successfully!")

text = "Python was developed by Guido van Rossum."

tokens = tokenizer(text)

print("Token IDs:", tokens["input_ids"])
