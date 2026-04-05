import os
os.environ["TRANSFORMERS_NO_ADVISORY_WARNINGS"] = "1"


from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()

llm = ChatOpenAI(model="gpt-4o-mini")

result = llm.invoke("why is the city famous for?")

print(result.content)