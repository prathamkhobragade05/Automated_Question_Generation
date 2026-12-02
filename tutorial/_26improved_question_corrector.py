
import spacy

nlp = spacy.load("en_core_web_sm")

def correct_question(answer, context):

    doc = nlp(context)

    for sentence in doc.sents:

        text = sentence.text.strip()

        # Pattern: Subject + was developed by + PERSON
        if answer in text and "developed by" in text.lower():

            subject = text.split("was developed by")[0].strip()

            return f"Who developed {subject}?"

        # Pattern: Subject + was founded by + PERSON
        if answer in text and "founded by" in text.lower():

            subject = text.split("was founded by")[0].strip()

            return f"Who founded {subject}?"

    return "Could not generate a corrected question."


context = "Python was developed by Guido van Rossum in 1991."

answer = "Guido van Rossum"

question = correct_question(answer, context)

print("Context:", context)
print("Expected Answer:", answer)
print("Corrected Question:", question)
