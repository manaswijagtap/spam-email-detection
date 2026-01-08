# Email Spam Detector Web App

This is a simple Python-based web application for detecting spam emails using Streamlit and a basic machine learning model (Naive Bayes).

## Features

- Input email text in a text area
- Classify as Spam or Not Spam with colored alerts
- Uses a rule-based ML approach with a small training dataset

## Requirements

- Python 3.6+
- Streamlit
- Scikit-learn

## Installation

1. Clone or download this repository.
2. Install the required libraries:

   ```bash
   pip install streamlit scikit-learn
   ```

## Usage

1. Navigate to the project directory.
2. Run the application:

   ```bash
   streamlit run app.py
   ```

3. Open the displayed URL in your browser (usually http://localhost:8501).
4. Enter email text in the provided area and click "Check Email".

## How It Works

The app uses a Naive Bayes classifier trained on a small hardcoded dataset of emails. It vectorizes the text and predicts spam/ham.

Suitable for beginners to learn Python, ML basics, and web apps.

