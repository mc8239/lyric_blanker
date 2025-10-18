import streamlit as st
from lyrics_blanker import blank_text

st.title("Lyrics Blanker")

st.write("Paste your song lyrics below, choose how many words to blank out, and get a version with blanks to practice with.")

text = st.text_area("Lyrics", height=200)
percent = st.slider("Percentage of words to blank", 0, 100, 20)
excluded_words_str = st.text_input("Words to exclude (comma-separated)")

if st.button("Blank Lyrics"):
    if text:
        excluded_words = {word.strip().lower() for word in excluded_words_str.split(",")}
        blanked_lyrics = blank_text(text, percent, excluded_words)
        st.text_area("Blanked Lyrics", blanked_lyrics, height=200)
    else:
        st.warning("Please enter some lyrics.")
