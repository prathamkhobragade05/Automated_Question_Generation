
import spacy

nlp = spacy.load("en_core_web_sm")

def correct_question(question, answer, context):

    doc = nlp(answer)

    answer_type = doc.ents[0].label_ if doc.ents else "UNKNOWN"

    # Basic PERSON question correction
    if answer_type == "PERSON":
        if not question.lower().startswith("who"):
            sentences = list(nlp(context).sents)

            for sentence in sentences:
                if answer.lower() in sentence.text:
                    return "Who " + sentence.text.replace(
                        answer, "___"
                    ).strip().rstrip(".") + "?"

    return question


context = "Python was developed by Guido van Rossum in 1991."

answer = "Guido van Rossum"

question = "Python was developed by what company in 1991?"

corrected = correct_question(question, answer, context)

print("Original Question:", question)
print("Corrected Question:", corrected)
print("Expected Answer:", answer)
