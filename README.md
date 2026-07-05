# 🏥 Medical Insurance Cost Prediction

An end-to-end Machine Learning project that predicts **medical insurance costs** based on an individual's demographic and health-related information. The project covers the complete ML workflow, including data preprocessing, exploratory data analysis (EDA), feature engineering, model comparison, hyperparameter tuning, pipeline creation, and Streamlit deployment.

---

## 📌 Project Overview

Medical insurance companies estimate a customer's expected medical expenses based on several factors such as age, BMI, smoking status, and family size. This project predicts the expected **medical insurance cost (charges)** using regression algorithms.

---

## 🎯 Objective

Build a machine learning model that accurately predicts a person's medical insurance charges using demographic and health information.

---

## 📂 Dataset Information

The dataset contains the following features:

| Feature | Description |
|---------|-------------|
| Age | Age of the insured person |
| Sex | Gender (Male/Female) |
| BMI | Body Mass Index |
| Children | Number of dependent children |
| Smoker | Whether the person is a smoker |
| Region | Residential region in the US |
| Charges | Medical insurance cost (Target Variable) |

---

## ⚙️ Project Workflow

### 1. Dataset Understanding
- Dataset Loading
- Shape
- Data Types
- Statistical Summary
- Duplicate Value Check
- Missing Value Analysis

### 2. Exploratory Data Analysis (EDA)
- KDE Plots
- Boxplots
- Countplots
- Scatter Plots
- Outlier Analysis

### 3. Feature Engineering
Created additional features:
- Family Size
- BMI Category
- Age Group
- BMI × Age

### 4. Data Preprocessing
- Missing Value Imputation
- One-Hot Encoding
- Feature Scaling
- ColumnTransformer
- Scikit-Learn Pipeline

### 5. Model Training
The following regression algorithms were compared:

- Linear Regression
- Decision Tree Regressor
- Random Forest Regressor
- Extra Trees Regressor
- Gradient Boosting Regressor
- AdaBoost Regressor
- K-Nearest Neighbors
- Support Vector Regressor (SVR)

### 6. Hyperparameter Tuning
- RandomizedSearchCV

### 7. Model Evaluation
Evaluation Metrics:
- MAE (Mean Absolute Error)
- RMSE (Root Mean Squared Error)
- R² Score

### 8. Model Saving
- Joblib

### 9. Streamlit Deployment
Interactive web application for predicting medical insurance costs.

---

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-Learn
- Joblib
- Streamlit

---

## 📁 Project Structure

```
Medical-Insurance-Cost-Prediction/
│
├── app.py
├── medical_insurance_cost.pkl
├── insurance.csv
├── medical_insurance_prediction.ipynb
├── requirements.txt
├── README.md
├── LICENSE
└── .gitignore
```

---

## 🚀 Installation

Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/Medical-Insurance-Cost-Prediction.git
```

Move into the project folder

```bash
cd Medical-Insurance-Cost-Prediction
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run the Streamlit application

```bash
streamlit run app.py
```

---

## 💻 Input Features

The user enters:

- Age
- Gender
- BMI
- Number of Children
- Smoker Status
- Region

The application automatically generates engineered features:

- Family Size
- BMI Category
- Age Group
- BMI × Age

before making the prediction.

---

## 📊 Evaluation Metrics

The model was evaluated using:

- Mean Absolute Error (MAE)
- Root Mean Squared Error (RMSE)
- R² Score

---

## 🎯 Features

- Complete End-to-End Machine Learning Project
- Data Cleaning
- Exploratory Data Analysis
- Feature Engineering
- Pipeline Implementation
- Model Comparison
- Streamlit Web Application
- Easy-to-use User Interface

---

# 🏥 Medical Insurance Cost Prediction

🚀 **Live Demo:** https://medical-insurance-cost-prediction-4y8vs7khrugkuvnkzmej2r.streamlit.app/

An end-to-end Machine Learning project that predicts medical insurance costs...

## 🤝 Contributing

Contributions, issues, and feature requests are welcome.

---

## 📜 License

This project is licensed under the MIT License.

---

## 👩‍💻 Author

**Sushma**

GitHub: https://github.com/sushma915
