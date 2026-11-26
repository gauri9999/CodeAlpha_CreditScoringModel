# 💳 Credit Scoring Model Using Machine Learning

## 📌 Project Overview

The Credit Scoring Model is a Machine Learning-based application designed to predict customer creditworthiness using historical financial and credit-related information.

The project uses classification algorithms to classify customers into two categories:

- GOOD – Good credit category
- BAD – Bad credit category

A Streamlit web application provides an interactive interface where users can enter customer details and get predictions.

## 🎯 Project Objectives

- Predict customer credit risk using Machine Learning.
- Perform data preprocessing and feature engineering.
- Train and compare multiple classification algorithms.
- Evaluate models using different performance metrics.
- Develop an interactive web application using Streamlit.

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Matplotlib
- Seaborn
- Streamlit
- Joblib
- Google Colab

## 📊 Dataset

**Dataset:** German Credit Dataset (OpenML)

- Total Records: 1,000
- Total Features: 20
- Target Column: class
- Classes: GOOD and BAD

## 🤖 Machine Learning Models

The following classification algorithms were implemented:

1. Logistic Regression
2. Decision Tree Classifier
3. Random Forest Classifier

## 📈 Model Evaluation Results

| Model | Accuracy | Precision | Recall | F1-Score | ROC-AUC |
|---|---:|---:|---:|---:|---:|
| Logistic Regression | 70.5% | 77.55% | 81.43% | 79.44% | 75.29% |
| Decision Tree | 68.5% | 72.51% | 88.57% | 79.74% | 67.96% |
| Random Forest | **76.5%** | **78.53%** | **91.43%** | **84.49%** | **78.51%** |

**Best Performing Model:** Random Forest Classifier

## 🌐 Web Application

The project includes an interactive Streamlit web application.

### Application Features

- Customer financial details input form.
- Credit risk prediction.
- GOOD and BAD category classification.
- Model-estimated probability display.
- Interactive user interface.

## 📂 Project Structure

```text
CodeAlpha_CreditScoringModel/
│
├── app.py
├── requirements.txt
├── credit_scoring_model.pkl
├── credit_scaler.pkl
├── feature_columns.pkl
├── feature_info.pkl
└── README.md
```

## 🚀 How to Run the Project

1. Clone or download this repository.
2. Install the required libraries:

```bash
pip install -r requirements.txt
```

3. Run the Streamlit application:


https://codealphacreditscoringmodel-9nazn8hrednnax95zwlqmd.streamlit.app/
```

4. Open the local URL provided by Streamlit.

## 📌 Conclusion

This project demonstrates how Machine Learning classification algorithms can be used for educational credit risk prediction.

The Random Forest Classifier achieved the best performance among the three evaluated models, with 76.5% accuracy and an 84.49% F1-score.

## ⚠️ Disclaimer

This project is developed for educational and internship purposes only. Predictions are not actual loan approvals or financial recommendations.

