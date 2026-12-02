
import spacy
import random

nlp = spacy.load("en_core_web_sm")

text = input("Enter educational text: ")

doc = nlp(text)

# Extract candidate answers
answers = []

for entity in doc.ents:
    if entity.label_ in ["PERSON", "DATE", "GPE", "ORG"]:
        if entity.text not in answers:
            answers.append(entity.text)

print("\nCandidate Answers:")
print(answers)

questions = []

# Generate questions
for sentence in doc.sents:

    for answer in answers:

        if answer not in sentence.text:
            continue

        question = sentence.text.replace(
            answer, "________", 1
        )

        questions.append({
            "question": question,
            "answer": answer
        })


print("\nGENERATED MCQs")

output = []

for i, item in enumerate(questions, 1):

    answer = item["answer"]

    # Find the answer's entity type
    answer_type = None

    for entity in doc.ents:
        if entity.text == answer:
            answer_type = entity.label_
            break

    # Find distractors of the same entity type
    distractors = []

    for entity in doc.ents:
        if (
            entity.label_ == answer_type
            and entity.text != answer
            and entity.text not in distractors
        ):
            distractors.append(entity.text)

    options = [answer] + distractors[:3]
    random.shuffle(options)

    print(f"\nQ{i}: {item['question']}")

    for j, option in enumerate(options):
        print(chr(65 + j) + ".", option)

    print("Correct Answer:", answer)

    output.append(
        f"Q{i}: {item['question']}\n"
        f"Options: {options}\n"
        f"Answer: {answer}\n"
    )

with open("_20generated_questions.txt", "w", encoding="utf-8") as file:
    file.write("\n".join(output))

print("\nQuestions saved to _20generated_questions.txt")
