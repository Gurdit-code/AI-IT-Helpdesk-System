
import pandas as pd
import joblib

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score

# Load dataset
data = pd.read_csv("ml/tickets.csv")

# Category model
X_train, X_test, y_train, y_test = train_test_split(
    data["description"], data["category"],
    test_size=0.25, random_state=42, stratify=data["category"]
)

category_model = Pipeline([
    ("tfidf", TfidfVectorizer()),
    ("model", LogisticRegression(max_iter=1000))
])

category_model.fit(X_train, y_train)
predictions = category_model.predict(X_test)

print("\nCATEGORY MODEL")
print("Accuracy:", accuracy_score(y_test, predictions) * 100)
print("Precision:", precision_score(y_test, predictions, average="macro") * 100)
print("Recall:", recall_score(y_test, predictions, average="macro") * 100)
print("F1 Score:", f1_score(y_test, predictions, average="macro") * 100)

# Priority model
X_train, X_test, y_train, y_test = train_test_split(
    data["description"], data["priority"],
    test_size=0.25, random_state=42, stratify=data["priority"]
)

priority_model = Pipeline([
    ("tfidf", TfidfVectorizer()),
    ("model", LogisticRegression(max_iter=1000))
])

priority_model.fit(X_train, y_train)
predictions = priority_model.predict(X_test)

print("\nPRIORITY MODEL")
print("Accuracy:", accuracy_score(y_test, predictions) * 100)
print("Precision:", precision_score(y_test, predictions, average="macro") * 100)
print("Recall:", recall_score(y_test, predictions, average="macro") * 100)
print("F1 Score:", f1_score(y_test, predictions, average="macro") * 100)

# Save models
joblib.dump(category_model, "ml/category_model.pkl")
joblib.dump(priority_model, "ml/priority_model.pkl")

print("\nModels trained and saved successfully!")
