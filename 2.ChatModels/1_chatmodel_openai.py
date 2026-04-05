import os

from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

print("API KEY:", os.getenv("OPENAI_API_KEY"))

load_dotenv()

model = ChatOpenAI(model="gpt-4", temperature = 0)
result = model.invoke("joel name origin")

print(result.content)