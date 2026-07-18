from langchain_huggingface import HuggingFaceEndpoint, ChatHuggingFace
# from langchain_core.messages import HumanMessage
import streamlit as st
from dotenv import load_dotenv
#its Workinggggg
import warnings
from pydantic import PydanticDeprecatedSince20

# Suppress the Pydantic V1 -> V2 migration warnings
warnings.filterwarnings("ignore", category=PydanticDeprecatedSince20)

# Load environment variables (Make sure HUGGINGFACEHUB_API_TOKEN is in your .env file)
load_dotenv()

# 1. Initialize the base LLM
base_llm = HuggingFaceEndpoint(
   repo_id="meta-llama/Llama-3.1-8B-Instruct",
    task="text-generation",  # Keep this as is for the base initialization
    max_new_tokens=512,
    temperature=0.1
)

# 2. Wrap it with ChatHuggingFace to force the conversational route
model = ChatHuggingFace(llm=base_llm)

st.title("Research Tool")

user_input = st.text_input("Enter your prompt here fast")

if st.button("Submit"):
    if user_input:
        with st.spinner("Thinking..."):
            # 3. Format the input as a HumanMessage
            # messages = [HumanMessage(content=user_input)]
            messages = user_input  # Directly using the user input as the message
            
            # Invoke the wrapped model
            result = model.invoke(messages)
            
            # 4. Write the content returned
            st.write(result.content)
    else:
        st.warning("Please enter a prompt first!")