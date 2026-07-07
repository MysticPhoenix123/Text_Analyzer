print("Ilina Kirti Srinivasulu\n")
print("Topic: Text Analyser\n")

import streamlit as st
from textblob import TextBlob

st.title("Text Analyzer")
st.header("By Ilina")

Name = st.text_input("Enter name: ")
Age = st.number_input("Enter age: ", step = 1)
Gender = st.radio("Enter gender: ",["Female", "Male","Other"])

usertext = st.text_area("Enter any sentence of your choice: ")

if st.button("Submit"):
    blob = TextBlob(usertext)
    polarity = blob.sentiment.polarity
    subject = blob.sentiment.subjectivity

    if polarity > 0:
        st.success("It is a Positive sentence!")
    elif polarity == 0:
        st.warning("It is a Neutral sentence!")
    else:
        st.error("It is a Negative sentence!")

    if subject == 0:
        st.info("It is a Fact!")
    else:
        st.info("It is an Opinion!")

st.sidebar.header("Want to find out the emotion of your text!!!")
st.sidebar.subheader("Type in your sentence and find out 💖")

print("Thank You :)")
print(" ")