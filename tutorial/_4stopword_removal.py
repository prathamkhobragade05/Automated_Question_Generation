import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize as wt, sent_tokenize as st

text="""Artificial Intelligence is a branch of computer science.
Machine Learning is a subset of Artificial Intelligence.
Deep learning is part of Machine Learning."""

words=wt(text)
stop_words=set(stopwords.words('english'))

filtered_words=[
    word for word in words if word.lower() not in stop_words and word.isalpha()
]

print("original words:\n",words)
print("\nAfter stopword removal:\n",filtered_words)
