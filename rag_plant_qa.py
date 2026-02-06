import os
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import SentenceTransformerEmbeddings
from langchain_community.llms import HuggingFacePipeline
from transformers import pipeline

# --- CONFIG ---
faiss_path = "plants.faiss"
embedding_model = "sentence-transformers/all-MiniLM-L6-v2"
model_name = "google/flan-t5-base"  # lightweight base model
generation_kwargs = {
    "max_new_tokens": 200,
    "temperature": 0.7,
    "do_sample": True
}

# --- Create embeddings object ---
embeddings = SentenceTransformerEmbeddings(model_name=embedding_model)

# --- Load FAISS Vectorstore with embeddings ---
if not os.path.exists(faiss_path):
    raise FileNotFoundError(f"FAISS index not found at {faiss_path}. Run rebuild_faiss.py first.")

vectorstore = FAISS.load_local(
    faiss_path,
    embeddings,
    allow_dangerous_deserialization=True  # ✅ required for local FAISS files
)

# --- Setup HuggingFace LLM Pipeline ---
hf_pipeline = pipeline(
    task="text-generation",  # ✅ correct task
    model=model_name,
    **generation_kwargs
)
llm = HuggingFacePipeline(pipeline=hf_pipeline)

print("🌱 Plant RAG QA (type 'exit' to quit)")

while True:
    query = input("\nEnter your plant description or disease question: ").strip()
    if query.lower() in ["exit", "quit"]:
        print("👋 Goodbye!")
        break

    try:
        # --- Retrieve relevant documents ---
        docs = vectorstore.similarity_search(query, k=5)
        context_text = "\n\n".join([doc.page_content for doc in docs])

        # --- Generate answer using LLM ---
        prompt = f"Answer the question using the context below:\n\nContext:\n{context_text}\n\nQuestion:\n{query}\nAnswer:"
        answer = llm.invoke(prompt)

        print("\n✅ Answer:\n", answer)

    except ValueError as e:
        # Handle FAISS retrieval errors gracefully
        print("⚠️ Retrieval Error:", e)

    except Exception as e:
        print("❌ Unexpected Error:", e)
