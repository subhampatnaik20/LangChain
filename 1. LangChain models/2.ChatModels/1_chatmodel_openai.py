# import the chat model
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()

# Spectify which model of openAI are we communicating with
# model = ChatOpenAI(model='gpt-4', temperature=1.5, max_completion_tokens=10)
model = ChatOpenAI(model='gpt-4', temperature=1.5)



# result = model.invoke("What is the capital of India")
result = model.invoke("Write a 5 line poem on cricket")

print(result.content)