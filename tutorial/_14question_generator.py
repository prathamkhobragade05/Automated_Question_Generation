import spacy
nlp=spacy.load("en_core_web_sm")

def generate_defination_questions(text):
    doc=nlp(text)
    questions=[]

    for sentence in doc.sents:
        words=sentence.text.split()
        if "is a" in sentence.text.lower():
            subject=sentence.text.split(" is a ")[0]
            questions.append({
                "question":f"What is {subject}?",
                "answer":sentence.text
            })
    return questions

def generate_questions(text):
    doc=nlp(text)
    questions=[]

    for sentence in doc.sents:
        sentence_text=sentence.text
        for entity in sentence.ents:
            answer=entity.text
            if entity.label_=="PERSON":
                question=sentence_text.replace(answer,"_____")
                questions.append({
                    "question":"Who "+question,
                    "answer":answer
                })
            elif entity.label_=="DATE":
                question=sentence_text.replace(answer,"_____")
                questions.append({
                    "question":"When "+question,
                    "answer":answer
                })
            elif entity.label_=="GPE":
                question=sentence_text.replace(answer,"_____")
                questions.append({
                    "question":"Where "+question,
                    "answer":answer
                })
    return questions

text="""
Python was developed by Guido van Rossum in 1991.
Albert Einstein was born in Germany in 1879.
Google was founded by Larry Page in 1998.
"""
text="""Artificial Intelligence is a branch of computer science.
Machine Learning is a subset of Artificial Intelligence.
Deep learning is part of Machine Learning."""

results=generate_defination_questions(text)

for i, item in enumerate(results,1):
    print(f"\nQuestions {i}:{item['question']}")
    print("Answer:",item["answer"])