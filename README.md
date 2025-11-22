# Assessment Recommendation Analytics
Data-analytics focused project based on your Assessment Recommendation Engine.
It contains synthetic assessment data, scripts to compute similarity metrics (TF-IDF),
EDA, dashboards, and example API skeleton to serve recommendation/inference metadata.

Contents:
- data/assessments.csv : Synthetic assessment/question dataset
- notebooks/assessment_analysis.py : Analysis and TF-IDF similarity code
- app/streamlit_app.py : Streamlit app to explore question similarity and clusters
- api/recommendation_api.py : FastAPI skeleton exposing similarity endpoints (analytics-focused)
- sql/assessment_queries.sql : Example SQL queries
- requirements.txt : Python package requirements
