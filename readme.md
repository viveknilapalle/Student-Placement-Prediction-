# 🎓 Student Placement Prediction System

A Machine Learning-based web application that predicts whether a student is likely to be placed based on academic performance, technical skills, internships, projects, and other profile attributes.

The project demonstrates an end-to-end Machine Learning workflow, including data preprocessing, exploratory data analysis (EDA), model training, evaluation, and deployment using Flask.

---

## 📌 Features

- Data Cleaning and Preprocessing
- Outlier Detection and Treatment
- Categorical Feature Encoding
- Exploratory Data Analysis (EDA)
- Multiple Machine Learning Models
- Model Performance Comparison
- Student Placement Prediction
- Flask-based Web Application
- Professional User Interface

---

## 📂 Dataset

**Source:** Kaggle

Student Placement Prediction Dataset 2026

https://www.kaggle.com/datasets/sehaj1104/student-placement-prediction-dataset-2026

---

## 🛠️ Technologies Used

### Programming Language

- Python

### Libraries

- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Joblib

### Web Framework

- Flask

### Frontend

- HTML
- CSS
- Bootstrap

---

## 📊 Machine Learning Workflow

1. Data Collection
2. Data Cleaning
3. Missing Value Handling
4. Outlier Treatment using IQR Method
5. Feature Encoding
6. Exploratory Data Analysis
7. Feature Scaling
8. Train-Test Split
9. Model Training
10. Model Evaluation
11. Model Saving
12. Flask Deployment

---

## 🤖 Models Implemented

- Logistic Regression
- Decision Tree Classifier
- Random Forest Classifier
- K-Nearest Neighbors (KNN)
- XGBoost

---

## 📈 Evaluation Metrics

- Accuracy
- Confusion Matrix
- Classification Report
- Feature Importance

---

## 📁 Project Structure

```
Student-Placement-Prediction
│
├── app.py
├── placement_model.pkl
├── scaler.pkl
├── requirements.txt
│
├── dataset
│   └── student_placement.csv
│
├── notebooks
│   └── Student_Placement_Prediction.ipynb
│
├── templates
│   └── index.html
│
├── Results
│   └── Scrreenshots
│
├── static
│   └── style.css
│
└── README.md
```

---

## 🚀 Installation

Clone the repository

```bash
git clone https://github.com/yourusername/student-placement-prediction.git
```

Move into project directory

```bash
cd student-placement-prediction
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run the application

```bash
python app.py
```

Open

```
http://127.0.0.1:5000/
```

---

## 📷 Application Preview

(Add screenshots here)

- Home Page
![alt text](<Results/Screenshot 2026-08-12 101630.png>)
- Prediction Result
![alt text](<Results/Screenshot 2026-08-12 101638.png>)

---

## 🔮 Future Improvements

- Improve feature engineering
- Hyperparameter tuning
- Use XGBoost and CatBoost
- Deploy on Render or Railway
- Add SHAP Explainability
- Interactive dashboard
- Authentication system
- REST API support

