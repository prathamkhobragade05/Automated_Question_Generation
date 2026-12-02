import spacy
import random

nlp=spacy.load("en_core_web_sm")

text="""
Python was developed by Guido van Rossum in 1991.
Java was developed by James Gosling in 1995.
The World Wide Web was invented by Tim Berners-Leee.
"""
doc=nlp(text)

#Extract person names
people=[ent.text for ent in doc.ents if ent.label_=="PERSON"]

#Generate MCQs
for sentence in doc.sents:
    person=None

    for ent in sentence.ents:
        if ent.label_=="PERSON":
            person=ent.text
            break

    if person is None:
        continue

    question=sentence.text.replace(
        person,"_____"
    )

    options=[person]
    #Add incorect options
    distractors=[
        name for name in people
        if name!=person
    ]

    options.extend(distractors[:3])
    random.shuffle(options)

    print(f"\nQuestion:",question)

    for i, option in enumerate(options):
        print(chr(65+i)+".",option)

    print("Correct Answer: ",person)