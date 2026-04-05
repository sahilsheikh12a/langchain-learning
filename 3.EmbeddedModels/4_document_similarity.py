from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv
from sklearn.metrics.pairwise import  cosine_similarity
import numpy as np

load_dotenv()

embedding = OpenAIEmbeddings(model='text-embedding-3-large', dimensions=300)

documents = [
    "Radha",
    "Shreya Roy",
    "Priya",
    "Elizabeth",
    "Ritik",
    "Sahil",
    "Joel",
    "Srujan",
    "Shriddhi",
    "Kashish",
    "Arya",
    "Shreya Doye"

]

query = "Suraj"

doc_embeddings = embedding.embed_documents(documents)
query_embedding = embedding.embed_query(query)

print(cosine_similarity([query_embedding], doc_embeddings))
