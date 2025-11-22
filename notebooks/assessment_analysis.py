# assessment_analysis.py
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import linear_kernel
import numpy as np

df = pd.read_csv('../data/assessments.csv')
print('Rows:', len(df))
print(df.head())

# TF-IDF and similarity matrix
vect = TfidfVectorizer(stop_words='english', max_features=2000)
X = vect.fit_transform(df['text'].astype(str))
sim = linear_kernel(X, X)
# sample: print top 3 similar questions for question 0
top_idx = np.argsort(-sim[0])[1:4]
print('Top similar indices for question 0:', top_idx)
for i in top_idx:
    print(df.loc[i, 'text'][:120])
