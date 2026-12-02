
import spacy
from transformers import pipeline

# Load NLP models
print("Loading models...", flush=True)

nlp = spacy.load("en_core_web_sm")

generator = pipeline(
    "text2text-generation",
    model="valhalla/t5-small-qg-hl"
)

# Input passage
context = """
Python was developed by Guido van Rossum in 1991.
Google was founded by Larry Page and Sergey Brin.
"""

# Answers to generate questions for
answers = [
    "Guido van Rossum",
    "1991",
    "Google",
    "Larry Page"
]

def detect_answer_type(answer):
    doc = nlp(answer)
    return doc.ents[0].label_ if doc.ents else "UNKNOWN"


def generate_question(answer):

    highlighted = context.replace(
        answer,
        f"<hl>{answer}<hl>",
        1
    )

    result = generator(
        highlighted,
        max_length=64,
        num_beams=4
    )

    return result[0]["generated_text"]


def validate_question(question, answer_type):

    expected = {
        "PERSON": ["who"],
        "DATE": ["when"],
        "GPE": ["where"],
        "LOC": ["where"],
        "ORG": ["which", "what"]
    }

    words = expected.get(answer_type, [])

    return any(
        question.lower().startswith(word)
        for word in words
    )


def correct_question(answer, answer_type):

    if answer_type == "PERSON":

        doc = nlp(context)

        for sentence in doc.sents:

            text = sentence.text.strip()

            if answer in text and "was developed by" in text.lower():

                subject = text.split("was developed by")[0].strip()

                return f"Who developed {subject}?"

            if answer in text and "was founded by" in text.lower():

                subject = text.split("was founded by")[0].strip()

                return f"Who founded {subject}?"

    return None


# Main pipeline
print("\nAUTOMATED QUESTION GENERATION")
print("=" * 45)

for answer in answers:

    answer_type = detect_answer_type(answer)

    question = generate_question(answer)

    valid = validate_question(question, answer_type)

    if not valid:
        corrected = correct_question(answer, answer_type)

        if corrected:
            question = corrected

    print("\nAnswer:", answer)
    print("Answer Type:", answer_type)
    print("Question:", question)
    print("Validation:", "PASSED" if valid else "REVIEW REQUIRED")
