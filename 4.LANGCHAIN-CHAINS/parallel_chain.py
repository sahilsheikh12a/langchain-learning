from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableParallel

load_dotenv()

model1 = ChatOpenAI(model='gpt-4')
model2 = ChatOpenAI(model='gpt-4o')

prompt1 = PromptTemplate(
    template='Generate the notes of {topic} for a quiz test',
    input_variables=['topic']
)

prompt2 = PromptTemplate(
    template='Generate 5 short question answers from the follwing topic \n {topic}',
    input_variables=['topic']
)

prompt3 = PromptTemplate(
    template='Merge the provided notes and quiz into a single document \n notes -> {notes} and quiz -> {quiz}',
    input_variables=['notes', 'quiz']
)

parser = StrOutputParser()

parallel_chain = RunnableParallel(
    {
        'notes': prompt1 | model1 | parser,
        'quiz': prompt2 | model2 | parser
    }
)

merge_chain = prompt3 | model1 | parser

chain = parallel_chain | merge_chain

result = chain.invoke({'topic':'Machine Learning'})

print(result)

chain.get_graph().print_ascii()