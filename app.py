import streamlit as st
import pandas as pd

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

# Load Dataset
df = pd.read_csv("customer_reviews.csv")

# Convert Labels
df["Sentiment"] = df["Sentiment"].map({
    "Positive": 1,
    "Negative": 0
})

# Features and Target
X = df["Review"]
y = df["Sentiment"]

# Vectorization
vectorizer = TfidfVectorizer()
X_vectorized = vectorizer.fit_transform(X)

# Train Model
model = LogisticRegression()
model.fit(X_vectorized, y)

# Streamlit UI
st.title("Customer Review Sentiment Analysis")

st.write("Enter a review to predict sentiment")

review = st.text_area("Customer Review")

if st.button("Predict"):

    review_vector = vectorizer.transform([review])

    prediction = model.predict(review_vector)

    if prediction[0] == 1:
        st.success("✅ Positive Review")
    else:
        st.error("❌ Negative Review")
