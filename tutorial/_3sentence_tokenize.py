import nltk
from nltk.tokenize import word_tokenize as wt, sent_tokenize as st

text="""Artificial Intelligence is a branchof computer science.
Machine Learning is a subset of Artificial Intelligence.
Deep learning is part of Machine Learning."""

sentences=st(text)
for i, sentence in enumerate(sentences, start=1):
    print(f"Sentence {i}: {sentence}")
