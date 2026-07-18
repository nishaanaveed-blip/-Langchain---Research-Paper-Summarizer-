from langchain_groq import ChatGroq
from dotenv import load_dotenv
import streamlit as st
from langchain_core.prompts import PromptTemplate,load_prompt

load_dotenv()

model = ChatGroq(model="llama-3.3-70b-versatile")

st.header("Research Tool")

paper_input = st.selectbox("Select Research Paper Name", [
    "Select...", 
    "Attention is All You Need", 
    "BERT: Pretraining of Deep Bidirectional Transformers",
    "GPT-3: Language Models are Fewshot Learners"
])

style_input = st.selectbox("Select Explanation Style", [
    "Beginner Friendly", 
    "Technical",
    "Code Oriented", 
    "Mathematical"
])

length_input = st.selectbox("Select Explanation Length", [
    "Short (3-5 Paragraphs)", 
    "Medium (2-3 Paragraphs)", 
    "Long (detailed Explanation)"
])

# Use from_template for a cleaner and error-free definition

template=load_prompt('template.json')


if st.button("Summarize"):
    chain =template | model
    result = chain.invoke({
        "paper_input": paper_input,
        "style_input": style_input,
        "length_input": length_input
    })
    st.write(result.content)