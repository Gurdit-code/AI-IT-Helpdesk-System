import joblib

category_model = joblib.load("ml/category_model.pkl")
priority_model = joblib.load("ml/priority_model.pkl")


def predict_category(text):
    return category_model.predict([text])[0]


def predict_priority(text):
    return priority_model.predict([text])[0]