import streamlit as st

from sklearn.feature_extraction.text import CountVectorizer

from sklearn.naive_bayes import MultinomialNB

# Training data - small dataset for demonstration

# Labels: 0 for ham (not spam), 1 for spam

emails = [
    # Spam emails
    "Congratulations! You have won a free prize",
    "Win money now click here",
    "Limited offer buy now",
    "Free gift card available",
    "Earn cash fast from home",

    # Non-spam / college / professional emails
    "Dear students, the lecture is scheduled at 10 AM",
    "Please submit the assignment by Friday",
    "Meeting regarding project discussion tomorrow",
    "Your exam timetable has been updated",
    "Kindly find the attached report for review",
    "Let us connect to discuss the internship opportunity",
    "The class has been postponed to next week"
]

labels = [
    1, 1, 1, 1, 1,     # spam
    0, 0, 0, 0, 0, 0, 0  # not spam
]


# Vectorize the training data

vectorizer = CountVectorizer()

X_train = vectorizer.fit_transform(emails)

# Train a Naive Bayes classifier

clf = MultinomialNB()

clf.fit(X_train, labels)

def classify_email(email_text):

    """

    Classify the given email text as Spam or Not Spam using trained model.

    """

    # Transform the input text

    X_test = vectorizer.transform([email_text])

    # Predict

    prediction = clf.predict(X_test)[0]

    return "Spam" if prediction == 1 else "Not Spam"

# Streamlit UI

st.title("Email Spam Detector")

st.write("Enter the email text below to check if it's spam.")

# Text area for email input

email_text = st.text_area("Email Content", height=200)

# Button to trigger classification

if st.button("Check Email"):

    if email_text.strip():

        result = classify_email(email_text)

        if result == "Spam":

            st.error("⚠️ Spam Email Detected")

        else:

            st.success("✅ Safe Email")

    else:

        st.warning("Please enter some text to classify.")

