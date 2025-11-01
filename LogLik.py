import gensim
from gensim import corpora, models
from nltk.tokenize import word_tokenize
import nltk
from math import log
import numpy as np

# Sample documents
docs = ["cat dog fish", "dog fish", "cat bird", "fish bird", "cat dog", "dog bird"]

# Tokenize documents (basic split for toy data)
texts = [doc.lower().split() for doc in docs]

# Create dictionary and bag-of-words corpus
dictionary = corpora.Dictionary(texts)
corpus = [dictionary.doc2bow(text) for text in texts] # list of lists

# Train LDA model
lda_model = models.LdaModel(corpus=corpus, id2word=dictionary, num_topics=2, random_state=42)

# Print top words per topic
print("Top Words Per Topic:")
for idx, topic in lda_model.print_topics(num_words=4):
    print(f"Topic {idx}: {topic}")

# Log-perplexity: a proxy for log-likelihood
log_perplexity = lda_model.log_perplexity(corpus)
print("\nLog Perplexity (proxy for log-likelihood):", log_perplexity)


num_words = sum(cnt for doc in corpus for _, cnt in doc)
log_lik = -log_perplexity * num_words
print("Approximate Log Likelihood:", log_lik)

# Optional: print topic distribution for each document
print("\nDocument-Topic Distributions:")
for i, doc_bow in enumerate(corpus):
    print(f"Doc {i+1}: {lda_model.get_document_topics(doc_bow)}")
