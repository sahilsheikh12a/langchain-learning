from langchain_community.document_loaders import PyPDFLoader

loader = PyPDFLoader('GENAI_ML.pdf')

docs = loader.load()

print(len(docs))
print(docs[3].page_content)
print(docs[3].metadata)