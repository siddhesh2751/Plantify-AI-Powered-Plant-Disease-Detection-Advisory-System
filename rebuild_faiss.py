import pandas as pd
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import SentenceTransformerEmbeddings
from langchain.docstore.document import Document
from pathlib import Path

# --- CONFIG ---
csv_file = "disease_solutions.csv"  # your CSV file path
embedding_model = "sentence-transformers/all-MiniLM-L6-v2"
faiss_save_path = "plants.faiss"

# --- Load CSV ---
df = pd.read_csv(csv_file)
df = df.fillna("")  # avoid NaNs

# --- Prepare Documents ---
documents = []
for _, row in df.iterrows():
    content = (
        f"Crop: {row['crop']}\n"
        f"Disease: {row['disease']}\n"
        f"Cause: {row['cause']}\n"
        f"Treatment: {row['treatment']}\n"
        f"Prevention: {row['prevention']}"
    )
    documents.append(Document(page_content=content))

# --- Load Embeddings ---
embeddings = SentenceTransformerEmbeddings(model_name=embedding_model)

# --- Build FAISS Vectorstore ---
vectorstore = FAISS.from_documents(documents, embeddings)

# --- Save Vectorstore ---
save_path = Path(faiss_save_path)
if save_path.exists():
    # If it's a directory, remove it first to prevent WinError 183
    import shutil
    if save_path.is_dir():
        shutil.rmtree(save_path)
vectorstore.save_local(faiss_save_path)

print("✅ FAISS vectorstore successfully rebuilt and saved at:", faiss_save_path)
