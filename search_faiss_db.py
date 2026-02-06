import faiss
import pickle
from sentence_transformers import SentenceTransformer
import numpy as np
import os

# -----------------------------
# Configuration
# -----------------------------
FAISS_INDEX_PATH = "plants.faiss"
METADATA_PATH = "plants_meta.pkl"
TOP_K = 5  # Number of search results to return

# -----------------------------
# Load FAISS index and metadata
# -----------------------------
if not os.path.exists(FAISS_INDEX_PATH) or not os.path.exists(METADATA_PATH):
    print("❌ FAISS index or metadata not found. Run create_faiss_db.py first.")
    exit()

index = faiss.read_index(FAISS_INDEX_PATH)
with open(METADATA_PATH, "rb") as f:
    metadata = pickle.load(f)

# -----------------------------
# Load embedding model
# -----------------------------
model = SentenceTransformer("all-MiniLM-L6-v2")

# -----------------------------
# Search loop
# -----------------------------
print("🌱 Plantify Search - Enter a plant symptom/description (type 'exit' to quit)")

while True:
    query = input("\nEnter description: ").strip()
    if query.lower() == "exit":
        print("👋 Exiting Plantify search. Goodbye!")
        break

    # Convert query to embedding
    query_vector = model.encode([query], convert_to_numpy=True)

    # Search FAISS index
    distances, indices = index.search(query_vector, TOP_K)

    print(f"\nTop {TOP_K} matches:")
    for rank, (idx, dist) in enumerate(zip(indices[0], distances[0]), start=1):
        entry = metadata[idx]
        print(f"{rank}. Crop: {entry['crop']}, Disease: {entry['disease']}")
        print(f"   Cause: {entry['cause']}")
        print(f"   Treatment: {entry['treatment']}")
        print(f"   Prevention: {entry['prevention']}")
        print(f"   Distance: {dist:.4f}\n")
