from langchain_huggingface import HuggingFaceEmbeddings
embedding=HuggingFaceEmbeddings(model_name='')
text="islamabad is the capital of pakistan"
vector=embedding.embed_query(text)
print(str(vector))