import pandas as pd
import joblib

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline


data = pd.read_csv("ml/tickets.csv")

category_model = Pipeline([
    ("tfidf", TfidfVectorizer()),
    ("model", LogisticRegression())])

category_model.fit(data["description"], data["category"])


priority_model = Pipeline([
    ("tfidf", TfidfVectorizer()),
    ("model", LogisticRegression())])

priority_model.fit(data["description"], data["priority"])


joblib.dump(category_model, "ml/category_model.pkl")
joblib.dump(priority_model, "ml/priority_model.pkl")

print("Models trained successfully")