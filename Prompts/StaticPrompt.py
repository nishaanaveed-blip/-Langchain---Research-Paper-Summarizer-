from langchain_groq import ChatGroq
import streamlit as st
from dotenv import load_dotenv

# Load environment variables (Make sure GROQ_API_KEY is in your .env file)
load_dotenv()

# Corrected model name (lowercase)
model = ChatGroq(model="llama-3.3-70b-versatile")



st.title("Research Tool")

user_input = st.text_input("Enter your prompt here fast")

if st.button("Submit"):
    if user_input:
        # Fixed indentation (standardized to 4 spaces)
        result = model.invoke(user_input)
        st.write(result.content)
    else:
        st.warning("Please enter a prompt first!")