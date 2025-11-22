# streamlit_app.py - Assessment Analytics Dashboard (skeleton)
import streamlit as st
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import linear_kernel
import numpy as np

st.title('Assessment Recommendation Analytics')
df = pd.read_csv('data/assessments.csv')
st.write('Total questions:', len(df))

text = st.text_area('Paste a sample question to find similar questions', value='')
if st.button('Find similar') and text.strip():
    vect = TfidfVectorizer(stop_words='english', max_features=2000)
    X = vect.fit_transform(df['text'].astype(str).tolist() + [text])
    sim = linear_kernel(X[-1], X[:-1]).flatten()
    top = np.argsort(-sim)[:5]
    st.write(df.loc[top, ['question_id','topic','difficulty','text']])
