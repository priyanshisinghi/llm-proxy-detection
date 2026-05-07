from flask import Flask, request, jsonify
app = Flask(__name__)

@app.route("/echo", methods=["POST"])
def echo():
    data = request.json
    return jsonify({"response": "ECHO: " + data.get("prompt","")})

app.run(port=9000)
