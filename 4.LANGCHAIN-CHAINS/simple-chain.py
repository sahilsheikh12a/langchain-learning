import os
os.environ["TRANSFORMERS_NO_ADVISORY_WARNINGS"] = "true"

from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

prompt = PromptTemplate(
    template='Generate 5 interestign facts about {topic}',
    input_variables=['topic']

)

model = ChatOpenAI()

parser = StrOutputParser()


chain = prompt | model | parser

chain.get_graph().print_ascii()