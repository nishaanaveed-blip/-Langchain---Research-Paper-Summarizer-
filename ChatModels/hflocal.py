from langchain_huggingface import ChatHuggingFace,HuggingFacePipeline
llm=HuggingFacePipeline.from_model_id(
model_id='',
task='text-generation',
)
model=ChatHuggingFace(llm=llm)
result=model.invoke("what is the capital of pakistan")
print(result.content)