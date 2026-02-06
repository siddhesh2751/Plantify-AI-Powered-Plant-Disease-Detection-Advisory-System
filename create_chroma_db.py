import chromadb
from chromadb.config import Settings
from sentence_transformers import SentenceTransformer

# -----------------------------
# Initialize Chroma with persistence
# -----------------------------
client = chromadb.Client(Settings(
    chroma_db_impl="duckdb+parquet",  # enables persistent storage
    persist_directory="chroma_db"     # folder where DB will be stored
))

# -----------------------------
# Create or get a collection
# -----------------------------
collection_name = "plantify_collection"

# Check if collection exists
try:
    collection = client.get_collection(name=collection_name)
except:
    collection = client.create_collection(name=collection_name)

# -----------------------------
# Example data
# -----------------------------
documents = [
    "The rose is a beautiful flower.",
    "Aloe vera has medicinal properties.",
    "Sunflowers always turn towards the sun."
]
metadatas = [
    {"type": "flower", "color": "red"},
    {"type": "herb", "color": "green"},
    {"type": "flower", "color": "yellow"}
]
ids = ["doc1", "doc2", "doc3"]

# -----------------------------
# Create embeddings
# -----------------------------
model = SentenceTransformer("all-MiniLM-L6-v2")
embeddings = model.encode(documents).tolist()

# -----------------------------
# Add data to the collection
# -----------------------------
collection.add(
    documents=documents,
    metadatas=metadatas,
    ids=ids,
    embeddings=embeddings
)

# -----------------------------
# Persist database to disk
# -----------------------------
client.persist()

print("✅ Chroma database created and populated successfully!")
print("Stored in folder: chroma_db")
