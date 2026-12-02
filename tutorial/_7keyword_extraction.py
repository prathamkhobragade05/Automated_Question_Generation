#Part of Speech Tagging
#pos tagging identifies the grammatical category of each word in sentence(noun, verb, adjective, plural noun, etc)
#averaged_percetron_tagger_eng

import nltk
from nltk.tokenize import word_tokenize, sent_tokenize
from nltk.corpus import stopwords
from nltk import pos_tag

def extract_keywords(sentence):
    # step1
    words=word_tokenize(sentence)
    # step2
    tags=pos_tag(words)
    keywords=[]
    for word,tag in tags:
        if tag in ["NN","NNS","NNP","NNPS","JJ"]:
            keywords.append(word)
    return keywords

text="""Artificial Intelligence is a branch of computer science.
Machine Learning is a subset of Artificial Intelligence.
Deep learning is part of Machine Learning."""

sentences=sent_tokenize(text)
for sentence in sentences:
    keywords=extract_keywords(sentence)

    print("\nSentence:",sentence)
    print("Keywords:",keywords)
        