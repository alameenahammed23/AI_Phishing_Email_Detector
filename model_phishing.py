import pickle
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

from data_train import PHISHING_EMAILS, LEGITIMATE_EMAILS

# combine emails and create labels — 1 phishing, 0 legitimate
emails = PHISHING_EMAILS + LEGITIMATE_EMAILS
labels = [1] * len(PHISHING_EMAILS) + [0] * len(LEGITIMATE_EMAILS)

# convert emails to numbers and train the model
vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(emails)

model = LogisticRegression()
model.fit(X, labels)

# save model and vectorizer to a file so we don't retrain every time
with open("model.pkl", "wb") as f:
    pickle.dump((model, vectorizer), f)

print("model trained and saved!")


def predict(email_text):

    # load the saved model
    with open("model.pkl", "rb") as f:
        model, vectorizer = pickle.load(f)

    # convert new email to numbers and get probabilities
    X_new = vectorizer.transform([email_text])
    probs = model.predict_proba(X_new)[0]
    phish_prob = round(probs[1] * 100, 1)
    legit_prob = round(probs[0] * 100, 1)

    # convert probability into label and risk level
    if phish_prob >= 80:
        label = "PHISHING"
        risk  = "HIGH"
    elif phish_prob >= 50:
        label = "PHISHING"
        risk  = "MEDIUM"
    elif phish_prob >= 25:
        label = "LEGITIMATE"
        risk  = "LOW"
    else:
        label = "LEGITIMATE"
        risk  = "SAFE"

    # check for red flags using simple word matching
    signals = []
    text = email_text.lower()

    if "urgent" in text or "immediately" in text:
        signals.append("urgency words detected")
    if "http" in text:
        signals.append("link found in email")
    if "ssn" in text or "password" in text or "credit card" in text:
        signals.append("requests personal information")
    if "won" in text or "prize" in text or "lottery" in text:
        signals.append("prize or lottery mention")
    if "suspended" in text or "locked" in text:
        signals.append("account threat detected")
    if email_text.count("!") > 2:
        signals.append("too many exclamation marks")
    if not signals:
        signals.append("no major red flags found")

    # return results as a dictionary for streamlit to display
    return {
        "label":       label,
        "phishing":    phish_prob,
        "legitimate":  legit_prob,
        "risk":        risk,
        "signals":     signals,
    }