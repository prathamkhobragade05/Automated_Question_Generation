import spacy
import random

from sklearn.feature_extraction.text import TfidfVectorizer as tv

nlp =spacy.load("en_core_web_sm")

text="""
Python was developed by Guido van Rossum in 1991.
Java was developed by James Gosling in 1995.
The World Wide Web was invented by Tim Berners-Leee.

"""

#step1
doc=nlp(text)
sentences=[sent.text for sent in doc.sents]

#step2
vectorizer=tv(stop_words="english")
matrix=vectorizer.fit_transform(sentences)

keywords=vectorizer.get_feature_names_out()

#step3
scores=matrix.sum(axis=0).A1

keyword_scores=sorted(
    zip(keywords,scores),
    key=lambda x:x[1],
    reverse=True
)

print("Important Keywords:")
for word, score in keyword_scores[:10]:
    print(word,round(score,3))

#step4
print("\nGenerated MCQs")

for sentence in sentences:
    words=sentence.split()

    #find keyword present in this sentence
    selected=None

    for word, score in keyword_scores:
        for original_word in words:
            if original_word.lower().strip(".,")==word:
                selected=original_word.strip(".,")
                break
        if selected:
            break
    if not selected:
        continue

    question=sentence.replace(selected,"-----",1)
    options=[selected]
    distractors=[
        word for word, score in keyword_scores if word.lower() !=selected.lower()
    ]

    options.extend(distractors[:3])
    random.shuffle(options)

    print("\nQuestions :",question)

    for i, option in enumerate(options):
        print(chr(65+1)+".",option)
    print("Correct Answer:",selected)