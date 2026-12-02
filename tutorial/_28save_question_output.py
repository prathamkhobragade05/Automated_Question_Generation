
import spacy
from transformers import pipeline

print("Loading models...", flush=True)

nlp = spacy.load("en_core_web_sm")

generator = pipeline(
    "text2text-generation",
    model="valhalla/t5-small-qg-hl"
)

context = """
Python was developed by Guido van Rossum in 1991.
Google was founded by Larry Page and Sergey Brin.
Artificial Intelligence is a branch of computer science.
Machine Learning is a subset of Artificial Intelligence.
Deep learning is part of Machine Learning.
"""

answers = [
    "Guido van Rossum",
    "1991",
    "Google",
    "Larry Page"
]

expected_words = {
    "PERSON": ["who"],
    "DATE": ["when"],
    "GPE": ["where"],
    "LOC": ["where"],
    "ORG": ["what", "which"]
}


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
    words = expected_words.get(answer_type, [])

    return any(
        question.lower().startswith(word)
        for word in words
    )


def correct_question(answer, answer_type):
    if answer_type != "PERSON":
        return None

    for sentence in nlp(context).sents:
        text = sentence.text.strip()

        if answer in text and "was developed by" in text.lower():
            subject = text.split("was developed by")[0].strip()
            return f"Who developed {subject}?"

        if answer in text and "was founded by" in text.lower():
            subject = text.split("was founded by")[0].strip()
            return f"Who founded {subject}?"

    return None


# Generate and save questions
with open("_28_generated_questions_report.txt", "w", encoding="utf-8") as file:

    file.write("AUTOMATED QUESTION GENERATION REPORT\n")
    file.write("=" * 45 + "\n\n")

    for answer in answers:

        answer_type = detect_answer_type(answer)
        question = generate_question(answer)

        original_valid = validate_question(question, answer_type)

        if not original_valid:
            corrected = correct_question(answer, answer_type)

            if corrected:
                question = corrected

        # Validate the final question again
        final_valid = validate_question(question, answer_type)

        status = "PASSED" if final_valid else "REVIEW REQUIRED"

        report = (
            f"Answer: {answer}\n"
            f"Answer Type: {answer_type}\n"
            f"Question: {question}\n"
            f"Final Validation: {status}\n"
            + "-" * 40 + "\n"
        )

        print(report)
        file.write(report + "\n")

print("\nReport saved successfully!")
print("File: generated_questions_report.txt")
