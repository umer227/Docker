from flask import Flask, jsonify, request

app = Flask(__name__)


@app.route("/")
def home():
    return jsonify(message="Hello from Dockerized Flask ML app")


@app.route("/predict", methods=["POST"])
def predict():
    features = request.get_json().get("features", [])
    if not features:
        return jsonify(error="features required"), 400
    score = sum(features) / len(features)
    return jsonify(prediction=int(score > 0.5), score=round(score, 3))


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)