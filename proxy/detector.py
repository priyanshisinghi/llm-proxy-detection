import json, re

with open("rules/patterns.json") as f:
    patterns = json.load(f)["dangerous_phrases"]

def heuristic_score(prompt: str):
    score = 0
    for phrase in patterns:
        if re.search(phrase, prompt, re.IGNORECASE):
            score += 25
    return min(score, 100)
