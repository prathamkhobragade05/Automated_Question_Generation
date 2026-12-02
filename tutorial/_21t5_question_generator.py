from transformers import pipeline

print("Loading T5 model...")

generator = pipeline(
    "text2text-generation",
    model="valhalla/t5-small-qg-hl"
)

context = """
Python was developed by <hl>Guido van Rossum</hl>
in 1991.
"""

result = generator(
    context,
    max_length=64,
    num_beams=4
)

print("Generated Question:")
print(result[0]["generated_text"])