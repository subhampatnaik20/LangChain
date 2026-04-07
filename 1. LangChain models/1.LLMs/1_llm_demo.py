# Integration package between langchain and openAI
from langchain_openai import OpenAI
# From environment file it loads the secret key to the current file
from dotenv import load_dotenv

# Invoke the function to load the API key
load_dotenv()

# Spectify which model of openAI are we communicating with
llm = OpenAI(model='gpt-3.5-turbo-instruct')

# By the help of invoke function we will comunicating with the model gpt 3.5
result = llm.invoke("What is the capital of India")

print(result)