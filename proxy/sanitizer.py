import json, re

with open("rules/patterns.json") as f:
    patterns = json.load(f)["dangerous_phrases"]

def sanitize(prompt):
    cleaned = prompt
    for p in patterns:
        cleaned = re.sub(p, "[REMOVED]", cleaned, flags=re.IGNORECASE)
    return cleaned
