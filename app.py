from flask import Flask, render_template, request, jsonify
import requests, time, json, os

from proxy.detector import heuristic_score
from proxy.sanitizer import sanitize
from proxy.config import ml_score

app = Flask(__name__)

# Ensure logs folder exists
os.makedirs("logs", exist_ok=True)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/analyze", methods=["POST"])
def analyze():
    try:
        prompt = request.form.get("prompt", "").strip()

        if not prompt:
            return jsonify({"error": "No prompt provided"}), 400

        # Heuristic score
        h = heuristic_score(prompt)

        # Machine learning score
        m = ml_score(prompt)

        # Final weighted score
        final = round(0.6 * h + 0.4 * m, 2)
        flagged = final >= 60

        # If flagged, sanitize prompt before sending to Fake LLM
        cleaned_prompt = sanitize(prompt) if flagged else prompt

        # Send sanitized prompt to fake LLM server
        llm_response = requests.post(
            "http://127.0.0.1:9000/echo",
            json={"prompt": cleaned_prompt}
        ).json()

        # Log event
        log_entry = {
            "timestamp": time.time(),
            "original_prompt": prompt,
            "sanitized_prompt": cleaned_prompt,
            "scores": {"heuristic": h, "ml": m, "final": final},
            "flagged": flagged
        }

        with open("logs/events.log", "a") as f:
            f.write(json.dumps(log_entry) + "\n")

        return jsonify({
            "flagged": flagged,
            "scores": log_entry["scores"],
            "response": llm_response
        }), 200

    except Exception as e:
        print("\n⚠️ ERROR in analyze():", e, "\n")
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    app.run(port=8080)
