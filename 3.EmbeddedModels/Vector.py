from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

load_dotenv()

embedding = OpenAIEmbeddings(model='text-embedding-3-large', dimensions=300)

documents = [
    "Radha", "Shreya Roy", "Priya", "Elizabeth", "Ritik",
    "Sahil", "Joel", "Srujan", "Shriddhi", "Kashish", "Suraj", "Ketki", "Jacob",
    "Arya", "Shreya Doye", "mallu"
]

# Step 1: embeddings,
doc_embeddings = embedding.embed_documents(documents)

# Step 2: similarity matrix
sim_matrix = cosine_similarity(doc_embeddings)

# Step 3: collect all pairs (i < j)
pairs = []
n = len(documents)

for i in range(n):
    for j in range(i + 1, n):
        pairs.append((i, j, sim_matrix[i][j]))

# Step 4: sort by similarity (highest first)
pairs_sorted = sorted(pairs, key=lambda x: x[2], reverse=True)

# Step 5: greedy selection (no repeats)
used = set()
final_pairs = []

for i, j, score in pairs_sorted:
    if i not in used and j not in used:
        final_pairs.append((documents[i], documents[j], score))
        used.add(i)
        used.add(j)

# Step 6: print results
print("Closest disjoint pairs:\n")
for d1, d2, score in final_pairs:
    print(f"{d1} <-> {d2} : {score:.4f}")