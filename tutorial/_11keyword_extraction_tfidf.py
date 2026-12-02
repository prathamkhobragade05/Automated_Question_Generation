#TF-IDF : Term Frequency-Inverse Document Frequency
#It helps identify how important a word is within a documents campared with a collection of documents
#Term Frequency-How frequently a word appears in document.
#IDF-How rare of distinctive the word is across all documents
#   TFIDF(t,d)=TF(t,d)*IDF(t)
# Named Entity Recognition Identifies important real world entities in text
#identifying org, person, location,date etc

from sklearn.feature_extraction.text import TfidfVectorizer as tv

print("--------------11----------------")
def extract_keywords(text,top_n=5):
    #calculate TF-IDF model
    vectorizer=tv()

    #calculate TF-IDF scores
    matrix=vectorizer.fit_transform([text])

    #get words
    words=vectorizer.get_feature_names_out()

    scores=matrix.toarray()[0]

    results=sorted(
        zip(words,scores),
        key=lambda x:x[1],
        reverse=True
    )
    
    for word, score in results:
        print(word,":",round(score,3))
    print("--------------------")
    return results[:top_n]



text="""Artificial Intelligence is a branch of computer science.
Machine Learning is a subset of Artificial Intelligence.
Deep learning is part of Machine Learning."""

keywords=extract_keywords(text)
print("Important Keywords:\n")

#display scores
for word, score in keywords:
    print(word,":",round(score,3))
    