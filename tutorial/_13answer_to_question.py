import spacy

nlp=spacy.load("en_core_web_sm")

text="""
Python was developed by Guido van Rossum in 1991.
Google was founded by Larry Page in 1998.
"""

text="""
Albert Einstein was born in Germany in 1879.
He developed the theory of relativity.
The theory changed modern physics.
"""

doc=nlp(text)

for sentence in doc.sents:
    for entity in sentence.ents:
        if entity.label_=="PERSON":
            question=sentence.text.replace(entity.text,"_____")
            print("Answer:",entity.text)
            print("Question:","Who "+question.lower())
        elif entity.label_=="DATE":
            question=sentence.text.replace(entity.text,"_____")
            print("Answer:",entity.text)
            print("Question:","When "+question.lower())
        elif entity.label_=="GPE":
                    question=sentence.text.replace(entity.text,"_____")
                    print("Answer:",entity.text)
                    print("Question:","Where "+question.lower())
