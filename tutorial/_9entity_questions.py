#Named Entity Recognition Identifies important real world entities in text
#identifying org, person, location,date etc

import spacy

#load english nlp model
nlp=spacy.load("en_core_web_sm")

text="""
Google was founded by Larry Page and Sergey Brin
in California in 1988.
"""
#process text
doc=nlp(text)

#Extract entities
for entity in doc.ents:
    print("Entity:",entity.text,"| Category:",entity.label_)
    if entity.label_=="PERSON":
        print(f"Who is {entity.text}?")
    elif entity.label_=="DATE":
        print(f"When did the event happen?")
    elif entity.label_=="GPE":
        print(f"Where is {entity.text}?")
    elif entity.label_=="ORG":
        print(f"What is {entity.text}?")
        
    
