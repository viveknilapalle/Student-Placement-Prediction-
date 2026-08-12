from flask import Flask, render_template, request
import numpy as np
import joblib

app = Flask(__name__)

# Load model and scaler
model = joblib.load("placement_model.pkl")
scaler = joblib.load("scaler.pkl")


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():

    student_id = float(request.form["student_id"])
    age = float(request.form["age"])
    gender = int(request.form["gender"])
    cgpa = float(request.form["cgpa"])
    internships = float(request.form["internships"])
    projects = float(request.form["projects"])
    certifications = float(request.form["certifications"])
    coding = float(request.form["coding"])
    aptitude = float(request.form["aptitude"])
    communication = float(request.form["communication"])
    logical = float(request.form["logical"])
    hackathons = float(request.form["hackathons"])
    github = float(request.form["github"])
    linkedin = float(request.form["linkedin"])
    mock = float(request.form["mock"])
    attendance = float(request.form["attendance"])
    backlogs = float(request.form["backlogs"])
    extracurricular = float(request.form["extracurricular"])
    leadership = float(request.form["leadership"])
    volunteer = int(request.form["volunteer"])
    sleep = float(request.form["sleep"])
    study = float(request.form["study"])

    branch = request.form["branch"]
    tier = request.form["tier"]

    # One-hot encoding
    branch_civil = 1 if branch == "Civil" else 0
    branch_ece = 1 if branch == "ECE" else 0
    branch_eee = 1 if branch == "EEE" else 0
    branch_it = 1 if branch == "IT" else 0
    branch_mechanical = 1 if branch == "Mechanical" else 0
    # CSE -> all zeros

    tier2 = 1 if tier == "Tier 2" else 0
    tier3 = 1 if tier == "Tier 3" else 0
    # Tier 1 -> all zeros

    features = np.array([[
        student_id,
        age,
        gender,
        cgpa,
        internships,
        projects,
        certifications,
        coding,
        aptitude,
        communication,
        logical,
        hackathons,
        github,
        linkedin,
        mock,
        attendance,
        backlogs,
        extracurricular,
        leadership,
        volunteer,
        sleep,
        study,
        branch_civil,
        branch_ece,
        branch_eee,
        branch_it,
        branch_mechanical,
        tier2,
        tier3
    ]])

    scaled = scaler.transform(features)

    prediction = model.predict(scaled)[0]
    probability = model.predict_proba(scaled)[0][1] * 100

    if prediction == 1:
        result = "🎉 Student is likely to be Placed"
    else:
        result = "❌ Student is Not Likely to be Placed"

    return render_template(
        "index.html",
        prediction=result,
        probability=round(probability,2)
    )


if __name__ == "__main__":
    app.run(debug=True)