import os
# import HuggingFaceEndpoint to use hugging face API
from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from dotenv import load_dotenv

load_dotenv()


llm = HuggingFaceEndpoint(
    # Which model are we using
    # repo_id="TinyLlama/TinyLlama-1.1B-Chat-v1.0",
    repo_id="HuggingFaceH4/zephyr-7b-beta",
    # what task you want the model to preform
    task="text-generation"
)

# # Force Python to read the token
# hf_token = os.getenv("HF_TOKEN")

# llm = HuggingFaceEndpoint(
#     repo_id="HuggingFaceH4/zephyr-7b-beta",
#     task="text-generation",
#     huggingfacehub_api_token=hf_token  # Pass it explicitly here
# )

model = ChatHuggingFace(llm=llm)

result = model.invoke("What is the capital of India")

print(result.content)