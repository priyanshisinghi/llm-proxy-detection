import joblib
vec, clf = joblib.load("models/classifier.pkl")

def ml_score(prompt):
    return clf.predict_proba(vec.transform([prompt]))[0][1]*100
