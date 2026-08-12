# 🎓 Student Placement Prediction System

An end-to-end Machine Learning web application that predicts whether a student is likely to be placed based on academic performance, aptitude, projects, soft skills, extracurricular participation, placement training, and educational factors.

The project covers data cleaning, exploratory data analysis, business insights, feature preparation, model comparison, hyperparameter tuning, model interpretation, and Flask deployment.

## 📌 Project Highlights

- End-to-end Machine Learning pipeline
- Univariate, bivariate, and multivariate EDA
- Business-oriented placement insights
- Feature quality analysis
- StandardScaler-based preprocessing
- Comparison of 5 classification algorithms
- Hyperparameter tuning
- Logistic Regression coefficient and odds-ratio analysis
- Placement probability prediction
- Flask web application
- Saved model, scaler, and feature order

## 📂 Dataset

**Dataset:** Student Placement Prediction Dataset 2026  
**Source:** Kaggle  
**Dataset size:** 10,000 records and 12 columns  
**Target:** `PlacementStatus`

### Features Used for Modeling

```text
CGPA
Projects
Workshops/Certifications
AptitudeTestScore
SoftSkillsRating
ExtracurricularActivities
PlacementTraining
SSC_Marks
HSC_Marks
```

`StudentID` was excluded because it is an identifier. `Internships` was removed because all students had the same internship value and therefore it had no meaningful variation.

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- XGBoost
- Joblib
- Flask
- HTML
- CSS
- Bootstrap
- Jupyter Notebook
- Visual Studio Code

## 📊 Machine Learning Workflow

```text
Dataset Collection
        ↓
Data Cleaning
        ↓
Exploratory Data Analysis
        ↓
Feature Selection
        ↓
Feature Scaling
        ↓
Train-Test Split
        ↓
Baseline Model Training
        ↓
Model Comparison
        ↓
Hyperparameter Tuning
        ↓
Final Model Selection
        ↓
Coefficient Analysis
        ↓
Model Saving
        ↓
Flask Deployment
```

## 🔍 Exploratory Data Analysis

EDA included:

- Univariate analysis
- Bivariate analysis
- Multivariate analysis
- Correlation analysis
- Placement distribution
- CGPA vs Placement
- Aptitude Test Score vs Placement
- Soft Skills vs Placement
- Projects vs Placement
- Placement Training vs Placement
- Extracurricular Activities vs Placement
- SSC/HSC Marks vs Placement

### Key Findings

- Approximately 42% of students were placed.
- Higher CGPA was associated with better placement outcomes.
- AptitudeTestScore showed one of the strongest relationships with placement.
- Students with more projects generally showed better placement outcomes.
- Higher SoftSkillsRating was associated with placement.
- PlacementTraining showed a substantial difference in placement outcomes.
- ExtracurricularActivities showed a strong association with placement.
- SSC and HSC marks showed positive relationships with placement.

These findings represent associations in the dataset and should not be interpreted as proof of causation.

## 🤖 Models Implemented

1. Logistic Regression
2. Decision Tree Classifier
3. Random Forest Classifier
4. K-Nearest Neighbors (KNN)
5. XGBoost

Logistic Regression and Random Forest were further considered for hyperparameter tuning. Tuned Logistic Regression was selected as the final model.

## 🎯 Final Model Performance

**Final Model: Tuned Logistic Regression**

| Metric | Score |
|---|---:|
| Accuracy | **81%** |
| Precision - Not Placed | **84%** |
| Recall - Not Placed | **83%** |
| F1 - Not Placed | **83%** |
| Precision - Placed | **76%** |
| Recall - Placed | **78%** |
| F1 - Placed | **77%** |
| ROC-AUC | **0.884** |

## 📈 Model Interpretation

| Feature | Coefficient | 
|---|---:|
| AptitudeTestScore | 0.539 | 
| PlacementTraining | 0.347 | 
| ExtracurricularActivities | 0.332 | 
| SSC_Marks | 0.272 | 
| SoftSkillsRating | 0.254 | 
| Projects | 0.254 | 
| CGPA | 0.250 | 
| HSC_Marks | 0.233 | 
| Workshops/Certifications | 0.106 | 

AptitudeTestScore had the strongest positive coefficient, followed by PlacementTraining and ExtracurricularActivities. Coefficients represent model associations and do not establish causation.

## 💡 Business Recommendations

- Strengthen aptitude and reasoning preparation.
- Increase participation in structured placement-training programs.
- Encourage project-based learning.
- Conduct communication, group discussion, presentation, and mock interview sessions.
- Provide academic mentoring for students needing additional support.
- Encourage technical clubs, hackathons, sports, volunteering, and similar activities.

## 🌐 Flask Application

Users can enter:

- CGPA
- Projects
- Workshops/Certifications
- Aptitude Test Score
- Soft Skills Rating
- Extracurricular Activities
- Placement Training
- SSC Marks
- HSC Marks

The application returns:

- Placement prediction
- Placement probability

## 📁 Project Structure

```text
Student-Placement-Prediction
│
├── app.py
├── placement_model.pkl
├── scaler.pkl
├── features.pkl
├── requirements.txt
│
├── Dataset/
├── notebook/ 
├── Results/
│       └── Images
│
├── templates/
│   └── index.html
├── static/
│   └── style.css
├── documentation.docx
└── README.md
```

## 🚀 Installation

```bash
git clone https://github.com/yourusername/Student-Placement-Prediction.git
cd Student-Placement-Prediction
pip install -r requirements.txt
python app.py
```

Open:

```text
http://127.0.0.1:5000/
```

## 📷 Application Preview
![alt text](Results/output1.png)
![alt text](Results/output3.png)

## 🔮 Future Improvements

- Validate using real institutional placement data
- Additional feature engineering
- Cloud deployment
- REST API
- Interactive analytics dashboard
- Database integration
- Authentication system

## 👨‍💻 Author

**Vivek Nilapalle**
