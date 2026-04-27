from flask import Flask, request, jsonify
import pickle
import os
import numpy as np

app = Flask(__name__)

# load model safely
model_path = os.path.join(os.path.dirname(__file__), "model.pkl")
model = pickle.load(open(model_path, "rb"))

@app.route("/")
def home():
    return "ML API Running ---"

@app.route("/predict", methods=["POST"])
def predict():
    try:
        data = request.json

        area = data["area"]
        bedrooms = data["bedrooms"]

        prediction = model.predict([[area, bedrooms]])

        return jsonify({
            "predicted_price": float(prediction[0])
        })
    except Exception as e:
        return jsonify({"error": str(e)})

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8080))
    app.run(host="0.0.0.0", port=port, debug=False)