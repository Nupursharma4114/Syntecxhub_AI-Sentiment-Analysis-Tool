# 😊 AI Sentiment Analysis Tool

A Machine Learning-based Sentiment Analysis application that predicts whether a user review is **Positive** or **Negative** using **Natural Language Processing (NLP)** and **Logistic Regression**.

This project includes both a **Command Line Interface (CLI)** and an interactive **Streamlit Web Application**.

---

## 📸 Application Preview

![AI Sentiment Analysis Tool](images/app.png)

---

## 🚀 Features

- ✅ Predicts Positive or Negative sentiment
- ✅ Text preprocessing using NLP techniques
- ✅ TF-IDF Vectorization
- ✅ Logistic Regression Machine Learning Model
- ✅ Interactive Streamlit Web Application
- ✅ Command Line Interface (CLI)
- ✅ Clean and modular project structure
- ✅ Easy to use and extend

---

## 🛠️ Technologies Used

- Python
- Streamlit
- Scikit-learn
- Pandas
- Joblib
- Natural Language Processing (NLP)
- TF-IDF Vectorizer
- Logistic Regression

---

## 📁 Project Structure

```text
Syntecxhub_AI-Sentiment-Analysis-Tool/
│
├── dataset/
│   └── reviews.csv
│
├── images/
│   └── app.png
│
├── model/
│   ├── sentiment_model.pkl
│   └── vectorizer.pkl
│
├── src/
│   ├── preprocess.py
│   ├── predict.py
│   └── train_model.py
│
├── app.py
├── streamlit_app.py
├── requirements.txt
├── README.md
└── .gitignore
```

---

## ⚙️ Installation

### 1. Clone the Repository

```bash
git clone https://github.com/Nupursharma4114/Syntecxhub_AI-Sentiment-Analysis-Tool.git
```

### 2. Move into the Project Directory

```bash
cd Syntecxhub_AI-Sentiment-Analysis-Tool
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 🧠 Train the Model

Run:

```bash
python src/train_model.py
```

This will:

- Load the dataset
- Clean the text
- Convert text into TF-IDF vectors
- Train the Logistic Regression model
- Save the trained model and vectorizer

---

## 💻 Run the Command Line Version

```bash
python app.py
```

Example:

```text
Enter a review:
This phone is amazing!

Predicted Sentiment:
Positive
```

---

## 🌐 Run the Streamlit Web App

```bash
streamlit run streamlit_app.py
```

Then open:

```text
http://localhost:8501
```

---

## 🔄 Machine Learning Workflow

```text
User Review
     │
     ▼
Text Cleaning
     │
     ▼
TF-IDF Vectorization
     │
     ▼
Logistic Regression Model
     │
     ▼
Sentiment Prediction
```

---

## 📊 Model Information

| Feature | Value |
|---------|-------|
| Algorithm | Logistic Regression |
| Feature Extraction | TF-IDF Vectorizer |
| Dataset | Movie Reviews Dataset |
| Accuracy | **≈ 89%** |

---

## 🎯 Sample Predictions

| Review | Prediction |
|---------|------------|
| This phone is amazing! | 😊 Positive |
| I absolutely loved this movie. | 😊 Positive |
| Worst product ever. | 😞 Negative |
| This is terrible. | 😞 Negative |

---

## 🔮 Future Improvements

- Deep Learning (LSTM/BERT)
- Emotion Detection
- Multi-class Sentiment Classification
- REST API using FastAPI
- Docker Deployment
- Cloud Deployment
- User Authentication
- Database Integration

---

## 👩‍💻 Author

**Nupur Sharma**

📧 Engineering Student | AI & Machine Learning Enthusiast

### GitHub

https://github.com/Nupursharma4114

---

## ⭐ Support

If you found this project helpful, consider giving it a **⭐ Star** on GitHub!