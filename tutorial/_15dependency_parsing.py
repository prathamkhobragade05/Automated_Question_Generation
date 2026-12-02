import spacy

nlp=spacy.load("en_core_web_sm")

text="Guido van Rossum developed Python in 1991. James Gosling developed Java"

doc=nlp(text)

print("Word\tPOS\tDependency\tHead")

for token in doc:
    print(
        token.text,
        "\t",token.pos_,
        "\t",token.dep_,
        "\t",token.head.text
    )

def get_phrase(token):
    """Extract complete phrase from a dependency subtree."""

    tokens=list(token.subtree)
    start=min(t.i for t in tokens)
    end=max(t.i for t in tokens)+1

    return token.doc[start:end].text

def generate_questions(text):
    doc=nlp(text)
    questions=[]
    for token in doc:
        #find main verbs
        if token.pos_!="VERB":
            continue
        subject=None
        obj=None

        #identify subject and object
        for child in token.children:
            if child.dep_ in ["nsubj","nsubjpass"]:
                subject=child
            elif child.dep_ in ["dobj","obj"]:
                obj=child
        
        if subject is None or obj is None:
            continue

        subject_text=get_phrase(subject)
        object_text=get_phrase(obj)

        verb=token.lemma_

        #who question
        questions.append({
            "question":f"Who {verb}ed {object_text}?",
            "answer":subject_text 
        })

        #what question
        questions.append({
            "question":f"What did {subject_text} {verb}?",
            "answer":object_text 
        })
    return questions

results=generate_questions(text)

for i, item in enumerate(results,1):
    print(f"\nQ{i}:{item['question']}")
    print("Answer:",item["answer"])