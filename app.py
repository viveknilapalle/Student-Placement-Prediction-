from flask import Flask, render_template, request
import pandas as pd
import joblib

app = Flask(__name__)

# Load trained model, scaler and feature order
model = joblib.load("placement_model.pkl")
scaler = joblib.load("scaler.pkl")
features = joblib.load("features.pkl")


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():

    try:

        # Get form values
        data = {
            "CGPA": float(request.form["CGPA"]),
            "Projects": float(request.form["Projects"]),
            "Workshops/Certifications": float(
                request.form["Workshops_Certifications"]
            ),
            "AptitudeTestScore": float(
                request.form["AptitudeTestScore"]
            ),
            "SoftSkillsRating": float(
                request.form["SoftSkillsRating"]
            ),
            "ExtracurricularActivities": int(
                request.form["ExtracurricularActivities"]
            ),
            "PlacementTraining": int(
                request.form["PlacementTraining"]
            ),
            "SSC_Marks": float(
                request.form["SSC_Marks"]
            ),
            "HSC_Marks": float(
                request.form["HSC_Marks"]
            )
        }

        # Create DataFrame
        input_data = pd.DataFrame([data])

        # Maintain exact training feature order
        input_data = input_data[features]

        # Scale input
        input_scaled = scaler.transform(input_data)

        # Prediction
        prediction = model.predict(input_scaled)[0]

        # Probability
        probability = model.predict_proba(input_scaled)[0][1]

        if prediction == 1:
            result = "Likely to be Placed"
            result_class = "success"
        else:
            result = "Likely Not to be Placed"
            result_class = "danger"

        return render_template(
            "index.html",
            prediction=result,
            probability=round(probability * 100, 2),
            result_class=result_class,
            form_data=data
        )

    except Exception as e:

        return render_template(
            "index.html",
            error=str(e),
            form_data={}
        )


if __name__ == "__main__":
    app.run(debug=True)