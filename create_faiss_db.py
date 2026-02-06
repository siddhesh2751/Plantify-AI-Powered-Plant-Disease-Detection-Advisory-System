import pandas as pd
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import SentenceTransformerEmbeddings
import pickle

# Load your CSV
df = pd.read_csv("plants.csv")

# Combine text fields into one string per row
texts = [
    f"Crop: {row['Crop']}\nDisease: {row['Disease']}\nCause: {row['Cause']}\nTreatment: {row['Treatment']}\nPrevention: {row['Prevention']}"
    for _, row in df.iterrows()
]

# Save metadata
metadatas = df.to_dict(orient="records")
with open("plants_meta.pkl", "wb") as f:
    pickle.dump(metadatas, f)

# Initialize embeddings
embeddings = SentenceTransformerEmbeddings("sentence-transformers/all-MiniLM-L6-v2")

# Create FAISS vectorstore
vectorstore = FAISS.from_texts(
    texts=texts,
    embedding=embeddings
)

# Save vectorstore locally
vectorstore.save_local("plants.faiss")
print("✅ Vectorstore rebuilt successfully.")
