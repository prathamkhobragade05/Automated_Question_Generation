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
print("Extracted Answers:\n")

for entity in doc.ents:
    print("Answer:",entity.text)
    print("Type:",entity.label_)
    print("----------------------------")