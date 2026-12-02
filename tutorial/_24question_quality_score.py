
import spacy
import re

nlp = spacy.load("en_core_web_sm")

def evaluate_question(question, answer, context):

    score = 0
    feedback = []

    # 1. Grammar / question format
    if question.strip().endswith("?"):
        score += 20
        feedback.append("Question format: Good")
    else:
        feedback.append("Question format: Missing question mark")

    # 2. Relevance
    context_words = set(context.lower().split())
    question_words = set(question.lower().split())

    common_words = context_words.intersection(question_words)

    if len(common_words) >= 2:
        score += 25
        feedback.append("Relevance: Good")
    else:
        feedback.append("Relevance: Low")

    # 3. Answer type validation
    answer_doc = nlp(answer)
    answer_type = answer_doc.ents[0].label_ if answer_doc.ents else "UNKNOWN"

    expected_words = {
        "PERSON": ["who"],
        "DATE": ["when"],
        "GPE": ["where"],
        "LOC": ["where"],
        "ORG": ["which", "what"]
    }

    valid_words = expected_words.get(answer_type, [])

    if valid_words and any(
        question.lower().startswith(word)
        for word in valid_words
    ):
        score += 35
        feedback.append("Answer type: Good")
    else:
        feedback.append("Answer type: Needs review")

    # 4. Question length
    if 5 <= len(question.split()) <= 20:
        score += 20
        feedback.append("Question length: Good")
    else:
        feedback.append("Question length: Needs review")

    return score, feedback


# Example
context = "Python was developed by Guido van Rossum in 1991."

answer = "Guido van Rossum"
question = "Python was developed by what company in 1991?"

score, feedback = evaluate_question(
    question,
    answer,
    context
)

print("\nGenerated Question:", question)
print("Expected Answer:", answer)

print("\nQuality Score:", score, "/ 100")

for item in feedback:
    print("-", item)

if score >= 80:
    print("\nResult: High quality")
elif score >= 50:
    print("\nResult: Medium quality")
else:
    print("\nResult: Low quality - Review required")
