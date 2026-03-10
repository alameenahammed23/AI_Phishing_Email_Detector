# 🎣 AI Phishing Email Detector

A machine learning web app that classifies emails as phishing or legitimate
with a probability score and detailed explanation of why it was flagged.

> Built by a 1st year Cybersecurity student using Python and Machine Learning.

---

## 🌐 What it does

- Paste any email into the app
- It tells you if it is phishing or legitimate
- Shows a probability score e.g. 87% phishing
- Explains exactly what red flags were detected
- Risk levels — HIGH / MEDIUM / LOW / SAFE

---

## 🛠 Tech Stack

| Tool                 | Purpose                          |
|----------------------|----------------------------------|
| Python               | Core programming language        |
| Scikit-learn         | Machine Learning library         |
| TF-IDF               | Converts email text into numbers |
| Logistic Regression  | Classifies phishing vs legit     |
| Streamlit            | Web app interface                |
| Pickle               | Saves and loads trained model    |

---

## 🧠 How the ML works

Instead of writing manual rules, I trained a model to figure out
the patterns itself by studying examples.

1. Created 60 labeled emails — 30 phishing and 30 legitimate
2. TF-IDF converts each email into numbers
3. Logistic Regression learns the pattern from those numbers
4. Now it can classify brand new emails it has never seen before

---

## 📁 Project Structure
```
phishing-detector/
├── data_train.py        ← 60 labeled training emails
├── phishing_model.py    ← ML model — train, save, predict
├── streamlit_app.py     ← Web app UI
├── README.md            ← You are here
└── requirements.txt     ← Dependencies
```

---

## 🚀 How to run it

**1. Clone the repository**
```
git clone https://github.com/YOUR_USERNAME/phishing-email-detector.git
cd phishing-email-detector
```

**2. Install dependencies**
```
pip install -r requirements.txt
```

**3. Run the app**
```
streamlit run streamlit_app.py
```

**4. Open your browser at**
```
http://localhost:8501
```

---

## 📊 Example output

Email pasted:
> "URGENT! Your account has been suspended. Verify your SSN here: http://fake-login.xyz"

Result:
- 🚨 PHISHING — Risk Level: HIGH
- Phishing probability: 87%
- Red flags: urgency words detected, suspicious link found, requests personal information

---
