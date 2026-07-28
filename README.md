# 😊 Sentiment Analysis using NLP

## 📌 Project Overview

This project is an end-to-end **Sentiment Analysis** application built using **Natural Language Processing (NLP)** and **Machine Learning**. It predicts whether a given text expresses a **Positive** or **Negative** sentiment.

The project includes text preprocessing, TF-IDF feature extraction, multiple machine learning models, model comparison, and a user-friendly Streamlit web application for real-time predictions.

---

## 🚀 Features

* Text Cleaning & Preprocessing
* Stopword Removal
* Stemming using PorterStemmer
* TF-IDF Feature Extraction
* Multiple Machine Learning Models
* Model Performance Comparison
* Best Model Selection
* Model Serialization using Joblib
* Interactive Streamlit Web Application
* Real-time Sentiment Prediction

---

## 📂 Dataset

**Dataset:** Sentiment140 From Kaggle

The dataset contains approximately **1.6 million** labeled text samples.

### Classes

* Positive (1)
* Negative (0)

---

## 🛠️ Technologies Used

* Python
* Pandas
* NumPy
* Scikit-learn
* NLTK
* Joblib
* Streamlit
* Matplotlib
* Seaborn

---

## 📊 Machine Learning Workflow

1. Load Dataset
2. Exploratory Data Analysis (EDA)
3. Text Cleaning
4. Text Preprocessing
5. TF-IDF Vectorization
6. Train-Test Split
7. Model Training
8. Model Evaluation
9. Model Comparison
10. Save Best Model
11. Streamlit Deployment

---

## 🤖 Models Used

* Logistic Regression
* Multinomial Naive Bayes
* Linear Support Vector Machine (Linear SVM)

---

## 📈 Model Performance

| Model                   | Accuracy   |
| ----------------------- | ---------- |
| Logistic Regression     | **77.64%** |
| Linear SVM              | **77.56%** |
| Multinomial Naive Bayes | **75.99%** |

**Best Model:** Logistic Regression

---

## 📁 Project Structure

```text
Sentiment_Analysis/
│
├── app.py
├── sentiment_model.pkl
├── tfidf_vectorizer.pkl
├── requirements.txt
├── README.md
│──sentiment_analysis.ipynb
│──Dataset.csv
```

---

## ▶️ Installation

Clone the repository

```bash
git clone https://github.com/your-username/Sentiment-Analysis.git
```

Move into the project directory

```bash
cd Sentiment-Analysis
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

## 💻 Streamlit Application

The web application allows users to:

* Enter custom text
* Clean and preprocess the input
* Predict sentiment
* Display Positive or Negative results instantly

---

## 📷 Application Preview

Add screenshots of your Streamlit application here.

---

## 📌 Future Improvements

* Deep Learning (LSTM/GRU)
* BERT-based Sentiment Analysis
* Multi-class Sentiment Classification
* Emoji Detection
* Confidence Score Visualization
* Word Cloud
* Explainable AI using SHAP

---

## 👨‍💻 Author

**Prem Chougule**


## ⭐ If you found this project useful, consider giving it a star!
