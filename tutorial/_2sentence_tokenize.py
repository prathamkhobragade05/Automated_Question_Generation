import nltk
from nltk.tokenize import word_tokenize as wt, sent_tokenize as st

text="""Artificial Intelligence is a branchof computer science.
Machine Learning is a subset of Artificial Intelligence"""

# print(wt(text))
words=wt(text)
for word in words:
    print(word)

sentences=st(text)
for sentence in sentences:
    print(sentence)

