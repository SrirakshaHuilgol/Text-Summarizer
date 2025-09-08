import streamlit as st
from collections import Counter
import nltk
from nltk.corpus import stopwords
from nltk.tokenize import sent_tokenize, word_tokenize
from io import StringIO

# Download necessary NLTK data (run this once)
try:
    stopwords.words('english')
except LookupError:
    nltk.download('stopwords')
try:
    sent_tokenize("example.")
except LookupError:
    nltk.download('punkt')
try:
    word_tokenize("example")
except LookupError:
    nltk.download('punkt')

st.set_page_config(page_title="Basic Text Summarizer", layout="centered")
st.title("📝 Basic Text Summarizer")

text = st.text_area("Paste your long text below to summarize:", height=300)
summary_length = st.slider("Desired summary length (number of sentences):", min_value=1, max_value=10, value=3)

# Stop Word Customization
st.sidebar.header("Stop Word Options")
stop_word_choice = st.sidebar.radio("Choose Stop Words:", ["Default (English)", "Custom"])
custom_stop_words = []
if stop_word_choice == "Custom":
    custom_stop_words_str = st.sidebar.text_area("Enter custom stop words (comma-separated):", "")
    custom_stop_words = [word.strip() for word in custom_stop_words_str.split(',')]

if st.button("Summarize Text"):
    if text:
        stop_words = set(stopwords.words('english'))
        if stop_word_choice == "Custom":
            stop_words.update(custom_stop_words)

        words = word_tokenize(text.lower())
        original_word_count = len(words)
        words = [word for word in words if word.isalnum() and word not in stop_words]
        word_frequency = Counter(words)

        sentences = sent_tokenize(text)
        sentence_scores = {}
        for i, sentence in enumerate(sentences):
            sentence_words = word_tokenize(sentence.lower())
            score = 0
            for word in sentence_words:
                if word in word_frequency:
                    score += word_frequency[word]
            sentence_scores[i] = score

        ranked_sentences = sorted(sentence_scores, key=sentence_scores.get, reverse=True)
        top_sentences_indices = sorted(ranked_sentences[:summary_length])

        summary_sentences = [sentences[i] for i in top_sentences_indices]
        summary = " ".join(summary_sentences)
        summary_word_count = len(word_tokenize(summary))

        st.subheader("Summary:")
        st.write(summary)
        st.info(f"Original Word Count: {original_word_count}")
        st.info(f"Summary Word Count: {summary_word_count}")

        # Download Summary
        st.download_button(
            label="Download Summary as TXT",
            data=summary,
            file_name="summary.txt",
            mime="text/plain"
        )

    else:
        st.warning("Please enter some text to summarize.")