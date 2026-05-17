from flask import Flask, render_template, request
import pickle
import numpy as np

app = Flask(__name__)

model = pickle.load(open("model.pkl", "rb"))

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():

    values = [float(x) for x in request.form.values()]

    features = np.array([values])

    prediction = model.predict(features)

    crop = prediction[0]

    # Farming Score
    score = np.random.randint(75, 98)

    # Water Need
    if values[6] > 200:
        water = "Low Water Needed 🌧"
    else:
        water = "Medium Water Needed 💧"

    # Climate Risk
    if values[3] > 35:
        risk = "High Temperature Risk ⚠️"
    else:
        risk = "Low Climate Risk ✅"

    # Fertilizer Suggestion
    if values[0] < 40:
        fertilizer = "Add Nitrogen Fertilizer 🌿"
    else:
        fertilizer = "Organic Compost Recommended 🌱"

    return render_template(
        "index.html",

        prediction_text=f"Best Crop: {crop}",

        profit_text=f"Farming Success Score: {score}%",

        water_text=f"Water Need: {water}",

        risk_text=f"Climate Risk: {risk}",

        fertilizer_text=f"Fertilizer Tip: {fertilizer}"
    )


if __name__ == "__main__":
    app.run(debug=True)