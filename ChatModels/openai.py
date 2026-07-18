from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
load_dotenv()
model = ChatOpenAI(model='')
result= model.invoke("what is the capital of pakistan")
print(result)
print(result.content)