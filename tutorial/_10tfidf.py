#TF-IDF : Term Frequency-Inverse Document Frequency
#It helps identify how important a word is within a documents campared with a collection of documents
#Term Frequency-How frequently a word appears in document.
#IDF-How rare of distinctive the word is across all documents
#   TFIDF(t,d)=TF(t,d)*IDF(t)
# Named Entity Recognition Identifies important real world entities in text
#identifying org, person, location,date etc

from sklearn.feature_extraction.text import TfidfVectorizer as tv

print("--------------10----------------")

text="""Artificial Intelligence is a branch of computer science.
Machine Learning is a subset of Artificial Intelligence.
Deep learning is part of Machine Learning."""

documents=[
    "Artificial Intelligence helps machine perform tasks",
    "Machine Learning helps computers learn from data",
    "Deep Lerning is a subset of Machine Lerning"
]

#calculate TF-IDF model
vectorizer=tv()

#calculate TF-IDF scores
tfidf_matrix=vectorizer.fit_transform(documents)

#get words
words=vectorizer.get_feature_names_out()

#display scores
for i, doc in enumerate(documents):
    print("\nDocument:",doc)
    scores=tfidf_matrix[i].toarray()[0]
    for word, score in zip(words,scores):
        if score>0:
            print(word,":",round(score,3))
            