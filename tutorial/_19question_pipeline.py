
import spacy
from sklearn.feature_extraction.text import TfidfVectorizer

nlp = spacy.load("en_core_web_sm")

text = """
Python was developed by Guido van Rossum in 1991.
Java was developed by James Gosling in 1995.
Machine learning is a branch of artificial intelligence.
"""

# Step 1: Process text
doc = nlp(text)

# Step 2: Extract sentences
sentences = [sent.text for sent in doc.sents]

# Step 3: Extract keywords using TF-IDF
vectorizer = TfidfVectorizer(stop_words="english")
matrix = vectorizer.fit_transform(sentences)

keywords = vectorizer.get_feature_names_out()
scores = matrix.sum(axis=0).A1

keyword_scores = sorted(
    zip(keywords, scores),
    key=lambda x: x[1],
    reverse=True
)

important_keywords = [
    word for word, score in keyword_scores[:10]
]

print("IMPORTANT KEYWORDS")
print(important_keywords)

# Step 4: Generate questions
print("\nGENERATED QUESTIONS")

for sentence in sentences:

    sentence_doc = nlp(sentence)

    for entity in sentence_doc.ents:

        if entity.label_ == "PERSON":
            question = sentence.replace(
                entity.text, "_____"
            )

            print("\nQuestion:", question)
            print("Answer:", entity.text)

        elif entity.label_ == "DATE":
            question = sentence.replace(
                entity.text, "_____"
            )

            print("\nQuestion:", question)
            print("Answer:", entity.text)
