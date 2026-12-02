#context from text file

import spacy
from transformers import pipeline

print("Loading models...", flush=True)

nlp = spacy.load("en_core_web_sm")

generator = pipeline(
    "text2text-generation",
    model="valhalla/t5-small-qg-hl"
)

# Read context from text file
with open("AQG-input.txt", "r", encoding="utf-8") as file:
    context = file.read()

print("\nInput text loaded successfully!")

# Extract answers
doc = nlp(context)

# Extract useful named entities
answers = []

for entity in doc.ents:
    if entity.label_ in ["PERSON", "DATE", "GPE", "ORG", "LOC"]:
        if entity.text not in answers:
            answers.append(entity.text)

print("\nExtracted Answers:")
print(answers)

if not answers:
    print("No suitable answers found.")
    exit()

# Generate questions
with open(
    "AQG-output.txt",
    "w",
    encoding="utf-8"
) as file:

    file.write("AUTOMATED QUESTION GENERATION\n\n")
    file.write("Input Paragraph:\n")
    file.write(context + "\n\n")

    for answer in answers:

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

        question = result[0]["generated_text"]

        output = (
            f"Answer: {answer}\n"
            f"Question: {question}\n"
            + "-" * 40 + "\n"
        )

        print("\n" + output)
        file.write(output)

print("\nQuestions saved to custom_generated_questions.txt")
