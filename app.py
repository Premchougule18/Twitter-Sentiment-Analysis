import streamlit as st
import joblib
import re
import string
from nltk.corpus import stopwords
from nltk.stem import PorterStemmer
import nltk

# Download stopwords
nltk.download("stopwords")

# Load model
model = joblib.load("sentiment_model.pkl")
vectorizer = joblib.load("tfidf_vectorizer.pkl")

# Text Cleaning
stemmer = PorterStemmer()
stop_words = set(stopwords.words("english"))

def clean_text(text):

    text = text.lower()

    text = re.sub(r"http\S+", " ", text)

    text = re.sub(r"@\w+", " ", text)

    text = re.sub(r"#", " ", text)

    text = re.sub(r"\d+", " ", text)

    text = text.translate(str.maketrans("", "", string.punctuation))

    words = text.split()

    words = [
        stemmer.stem(word)
        for word in words
        if word not in stop_words
    ]

    return " ".join(words)


# ----------------------------
# Page Configuration
# ----------------------------
st.set_page_config(
    page_title="Twitter Sentiment Analysis",
    page_icon="😊",
    layout="centered"
)

# ----------------------------
# Custom CSS
# ----------------------------
st.markdown("""
<style>

.main{
    background-color:#f5f7fa;
}

.title{
    text-align:center;
    color:#1f77b4;
    font-size:42px;
    font-weight:bold;
}

.subtitle{
    text-align:center;
    color:gray;
    font-size:18px;
}

.result{
    font-size:28px;
    font-weight:bold;
    text-align:center;
}

.footer{
    text-align:center;
    color:gray;
    margin-top:40px;
}

</style>
""", unsafe_allow_html=True)

# ----------------------------
# Header
# ----------------------------

st.markdown("<p class='title'>Twitter Sentiment Analysis</p>", unsafe_allow_html=True)

st.markdown("<p class='subtitle'>Predict whether a Tweet is Positive or Negative using NLP</p>", unsafe_allow_html=True)

st.write("")

tweet = st.text_area(
    "Enter Tweet",
    height=180,
    placeholder="Type your tweet here..."
)

if st.button("Predict Sentiment"):

    if tweet.strip() == "":
        st.warning("Please enter some text.")

    else:

        clean = clean_text(tweet)

        vector = vectorizer.transform([clean])

        prediction = model.predict(vector)[0]

        st.write("")

        if prediction == 1:

            st.success("😊 Positive Sentiment")

        else:

            st.error("😞 Negative Sentiment")

        st.write("---")

        st.subheader("Original Tweet")

        st.write(tweet)

        st.subheader("Processed Tweet")

        st.write(clean)


st.write("---")

st.markdown(
    "<p class='footer'>Made with ❤️ using Streamlit | NLP Project</p>",
    unsafe_allow_html=True
)