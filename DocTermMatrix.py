import pandas as pd
import nltk
nltk.data.path.append('/Users/harounshah/Downloads/Research')
from nltk.corpus import inaugural
from nltk.corpus import reuters
from nltk.stem import PorterStemmer
stemmer = PorterStemmer()
import re
from sklearn.feature_extraction.text import CountVectorizer
vectorizer = CountVectorizer()
from sklearn.feature_extraction.text import TfidfVectorizer
tfidf_vectorizer = TfidfVectorizer()
from statistics import mean, median, quantiles

##################### DATA PREPROCESSING #####################

# Convert documents into text strings
docs = [reuters.raw(id) for id in reuters.fileids()]
doc_lens = [len(doc) for doc in docs]
print(mean(doc_lens))
print(median(doc_lens))
print(quantiles(doc_lens))

# Helper function to turn document string into word strings
"""
def preprocess(doc):
    # Remove punctuation
    doc = re.sub(r'[^\w\s]', '', doc)
        # [] - anything inside
        # ^ - negation
        # \w - letters
        # \s - spaces
    # Make lowercase
    doc = doc.lower()
    # Divide document strings into word strings
    words = doc.split()
    # Remove short words and apply stemming
    words = [stemmer.stem(word) for word in words if len(word) > 2]
    return words
processed_docs = [preprocess(doc) for doc in docs]
"""

# Helper function to create a vocabulary vector
"""def vocabulary(docs):
    vocab = []
    for doc in docs:
        for word in doc:
            if word in vocab:
                pass
            else:
                vocab.append(word)
    return vocab
vocab = vocabulary(processed_docs)"""

##################### DOCUMENT TERM MATRIX #####################

# Join token lists back into strings
#joined_docs = [' '.join(doc) for doc in processed_docs]

# Create document-term matrix
#dtm = vectorizer.fit_transform(joined_docs)
#dtmatrix = pd.DataFrame(dtm.toarray(), columns=vocab)
#dtmatrix.to_csv('dtmatrix.csv', index=False)
#print("Document-Term Matrix shape:", dtm.shape)
#print(dtmatrix)

# Create TF-IDF matrix
#tfidf_matrix = tfidf_vectorizer.fit_transform(joined_docs)

#tfidf = pd.DataFrame(tfidf_matrix.toarray(), columns=vocab)
#print(tfidf.head())