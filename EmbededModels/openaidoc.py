from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv
load_dotenv()
embedding=OpenAIEmbeddings(model='',dimesions=32)
documents=[
    "Islamabad is the capital of Pakistan",
    "Paris is the capital of France",
    "Delhi is th capital of India"
]
result=embedding.embed_documents(documents)
print(str(result))