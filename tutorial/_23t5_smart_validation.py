
import spacy
from transformers import pipeline

nlp = spacy.load("en_core_web_sm")

print("Loading T5 model...", flush=True)

generator = pipeline(
    "text2text-generation",
    model="valhalla/t5-small-qg-hl"
)

context = """
Python was developed by Guido van Rossum in 1991.
Google was founded in California.
"""

answers = [
    "Guido van Rossum",
    "1991",
    "California",
    "Google"
]

# Map answer types to expected question words
expected_words = {
    "PERSON": ["who"],
    "DATE": ["when"],
    "GPE": ["where"],
    "LOC": ["where"],
    "ORG": ["which", "what"]
}

for answer in answers:

    doc = nlp(answer)

    answer_type = doc.ents[0].label_ if doc.ents else "UNKNOWN"

    highlighted_context = context.replace(
        answer,
        f"<hl>{answer}<hl>"
    )

    result = generator(
        highlighted_context,
        max_length=64,
        num_beams=4
    )

    question = result[0]["generated_text"]

    expected = expected_words.get(answer_type, [])

    print("\n---------------------------")
    print("Answer:", answer)
    print("Entity type:", answer_type)
    print("Generated question:", question)

    if expected and any(
        question.lower().startswith(word)
        for word in expected
    ):
        print("Validation: PASSED")
    else:
        print("Validation: FAILED / REVIEW REQUIRED")
