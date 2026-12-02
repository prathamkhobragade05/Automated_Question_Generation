
from transformers import pipeline

# Load pretrained question generation model
generator = pipeline(
    "text2text-generation",
    model="valhalla/t5-small-qg-hl"
)

context = """
Python was developed by <hl>Guido van Rossum</hl>
in 1991. It is a popular programming language.
"""

result = generator(
    context,
    max_length=64,
    num_beams=4
)

print("Generated Question:")
print(result[0]["generated_text"])
