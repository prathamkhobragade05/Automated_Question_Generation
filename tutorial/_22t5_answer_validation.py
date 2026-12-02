
import spacy
from transformers import pipeline

print("Loading NLP models...", flush=True)

nlp = spacy.load("en_core_web_sm")

generator = pipeline(
    "text2text-generation",
    model="valhalla/t5-small-qg-hl"
)

# Input passage
context = "Python was developed by Guido van Rossum in 1991."

# Expected answer
answer = "Guido van Rossum"

# Detect answer type
doc = nlp(answer)

answer_type = doc.ents[0].label_ if doc.ents else "UNKNOWN"

print("\nAnswer:", answer)
print("Detected answer type:", answer_type)

# Highlight answer
highlighted_context = context.replace(
    answer,
    f"<hl>{answer}<hl>"
)

# Generate question
result = generator(
    highlighted_context,
    max_length=64,
    num_beams=4
)

question = result[0]["generated_text"]

print("\nGenerated Question:", question)

# Simple question validation
if answer_type == "PERSON":
    if question.lower().startswith("who"):
        print("Validation: PASSED")
    else:
        print("Validation: FAILED - Expected a WHO question")

elif answer_type == "DATE":
    if question.lower().startswith("when"):
        print("Validation: PASSED")
    else:
        print("Validation: FAILED - Expected a WHEN question")

else:
    print("Validation: Manual review required")
