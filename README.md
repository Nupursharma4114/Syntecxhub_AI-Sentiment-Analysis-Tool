# 😊 AI Sentiment Analysis Tool

An end-to-end **Machine Learning** project that analyzes the sentiment of user reviews and classifies them as **Positive** or **Negative** using **Natural Language Processing (NLP)** and **Logistic Regression**.

The application is built with **Python**, **Scikit-learn**, and **Streamlit**, providing an interactive web interface for real-time sentiment prediction.

---

## 🚀 Features

- 📊 Sentiment Analysis using Machine Learning
- 🧹 Text Preprocessing (Lowercasing, Cleaning, Removing Punctuation)
- 🔤 TF-IDF Vectorization
- 🤖 Logistic Regression Classifier
- 📈 Model Evaluation using:
  - Accuracy Score
  - Classification Report
  - Confusion Matrix
- 🌐 Interactive Streamlit Web Application
- 💾 Model Persistence using Joblib
- ⚡ Real-time Sentiment Prediction

---

## 🛠️ Tech Stack

| Category | Technologies |
|----------|--------------|
| Programming Language | Python 3 |
| Machine Learning | Scikit-learn |
| Data Processing | Pandas, NumPy |
| NLP | TF-IDF Vectorizer |
| Model | Logistic Regression |
| Web Framework | Streamlit |
| Model Storage | Joblib |

---

## 📂 Project Structure

```
Syntexchub_Sentiment_Analysis_Tool
│
├── dataset/
│   └── reviews.csv
│
├── model/
│   ├── sentiment_model.pkl
│   └── vectorizer.pkl
│
├── src/
│   ├── preprocess.py
│   ├── train_model.py
│   └── predict.py
│
├── app.py
├── streamlit_app.py
├── requirements.txt
├── README.md
└── .gitignore
```

---

## 📊 Dataset

- **Dataset:** IMDb Movie Reviews Dataset
- **Size:** 50,000 Reviews
- **Classes:**
  - Positive
  - Negative

The dataset is evenly balanced with positive and negative reviews, making it suitable for binary sentiment classification.

---

## ⚙️ Machine Learning Workflow

1. Load Dataset
2. Clean Text
3. TF-IDF Feature Extraction
4. Split Dataset into Training & Testing Sets
5. Train Logistic Regression Model
6. Evaluate Model Performance
7. Save Model
8. Predict Sentiment using Streamlit Web App

---

## 📈 Model Performance

| Metric | Value |
|---------|--------|
| Model | Logistic Regression |
| Feature Extraction | TF-IDF |
| Accuracy | ~89% |

The model demonstrates strong performance on the IMDb review dataset and provides reliable predictions for positive and negative sentiments.

---

## ▶️ Installation

Clone the repository

```bash
git clone https://github.com/Nupursharma4114/Syntexchub_Sentiment_Analysis_Tool.git
```

Move into the project folder

```bash
cd Syntexchub_Sentiment_Analysis_Tool
```

Create a virtual environment

```bash
python -m venv venv
```

Activate the virtual environment

### Windows

```bash
venv\Scripts\activate
```

### macOS/Linux

```bash
source venv/bin/activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

## 🧠 Train the Model

```bash
python src/train_model.py
```

---

## 🌐 Run the Web Application

```bash
streamlit run streamlit_app.py
```

Open your browser and visit:

```
http://localhost:8501
```

---

## 💡 Example Inputs

### Positive

```
This phone is amazing.
```

```
Excellent customer service.
```

```
I absolutely loved this movie.
```

---

### Negative

```
Worst product ever.
```

```
This is terrible.
```

```
Very disappointing experience.
```

---

## 📷 Screenshots

### Streamlit Home Page

_Add a screenshot here_

### Prediction Result

_Add a screenshot here_

---

## 🔮 Future Improvements

- Multi-class Sentiment Analysis (Positive, Neutral, Negative)
- Deep Learning using LSTM/BERT
- Confidence Score Prediction
- Explainable AI (SHAP/LIME)
- Cloud Deployment
- REST API Integration
- Docker Support

---

## 🎯 Learning Outcomes

Through this project, I gained practical experience in:

- Natural Language Processing (NLP)
- Data Cleaning
- Feature Engineering
- Machine Learning Model Training
- Model Evaluation
- Streamlit Web Application Development
- Git & GitHub
- Project Documentation

---

## 👩‍💻 Author

**Nupur**

Engineering Student | AI & Machine Learning Enthusiast

---

## 📄 License

This project is intended for educational and portfolio purposes.