from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv

load_dotenv()

# Change the model string here:
model = ChatGoogleGenerativeAI(model="gemini-2.5-flash")

result = model.invoke("what is the capital of pakistan")
print(result.content)
