# recommendation_api.py - analytics-focused FastAPI skeleton
from fastapi import FastAPI
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import linear_kernel

app = FastAPI()
df = pd.read_csv('data/assessments.csv')
vect = TfidfVectorizer(stop_words='english', max_features=2000)
X = vect.fit_transform(df['text'].astype(str))

@app.get('/similar/{qid}')
def get_similar(qid: int, top: int = 5):
    sim = linear_kernel(X[qid:qid+1], X).flatten()
    idx = (-sim).argsort()[1:top+1]
    return df.loc[idx, ['question_id','topic','difficulty','text']].to_dict(orient='records')
