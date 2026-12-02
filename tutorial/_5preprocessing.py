import nltk
from nltk.tokenize import word_tokenize, sent_tokenize
from nltk.corpus import stopwords


def preprocess_text(text):
    sentences=sent_tokenize(text)

    stop_words=set(stopwords.words('english'))

    processed_data=[]

    for sentence in sentences:
        words=word_tokenize(sentence)

        #stopword tokenization
        filtered_words=[
            word for word in words if word.lower() not in stop_words and word.isalpha()
        ]

        processed_data.append({
            "sentence":sentence,
            "keywords":filtered_words
        })

    return processed_data


text="""Artificial Intelligence is a branch of computer science.
Machine Learning is a subset of Artificial Intelligence.
Deep learning is part of Machine Learning."""


result=preprocess_text(text)

for item in result:
    print("\nSentence:",item["sentence"])
    print("\nKeywords:",item["keywords"])
        