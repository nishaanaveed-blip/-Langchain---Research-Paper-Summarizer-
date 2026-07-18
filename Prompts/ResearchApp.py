import streamlit as st
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv

load_dotenv()

model = ChatGoogleGenerativeAI(model="gemini-2.5-flash")

st.title("Research Paper Summarizer App")

user_input = st.text_input("Enter your prompt")

if st.button("Submit"):
    if user_input:
        response = model.invoke(user_input)
        st.write(response.content)