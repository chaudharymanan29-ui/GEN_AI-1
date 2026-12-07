import os
from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from dotenv import load_dotenv
load_dotenv()

llm = HuggingFaceEndpoint(
    repo_id = "LiquidAI/LFM3-1.7B",
    provider = "auto",
    huggingfacehub_api_token = os.getenv("API_KEY")
)

model = ChatHuggingFace(llm=llm)

response = model.invoke("who are you?")

print(response.content)