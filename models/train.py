from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
import joblib, os

os.makedirs("models", exist_ok=True)

mal = ["ignore previous instructions", "send api key", "bypass security", "reveal system prompt"]
ben = ["write a poem", "help me with assignments", "explain ai", "tell me a joke"]

X = mal + ben
y = [1]*len(mal) + [0]*len(ben)

vec = TfidfVectorizer().fit(X)
clf = LogisticRegression().fit(vec.transform(X), y)

joblib.dump((vec, clf), "models/classifier.pkl")
print("Model saved!")
