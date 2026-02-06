import os
import pandas as pd
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain.schema import Document
from transformers import AutoTokenizer, AutoModelForCausalLM, pipeline
import re

# ---------- CONFIG ----------
CSV_PATH = "disease_solutions.csv"
FAISS_PATH = "plants.faiss"
EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"
LM_MODEL = "gpt2-medium"
MAX_TOKENS = 200

# ---------- LOAD VECTORSTORE ----------
embeddings = HuggingFaceEmbeddings(model_name=EMBEDDING_MODEL)
if os.path.exists(FAISS_PATH):
    vectorstore = FAISS.load_local(
        FAISS_PATH, embeddings, allow_dangerous_deserialization=True
    )
else:
    df = pd.read_csv(CSV_PATH)
    docs = []
    for _, row in df.iterrows():
        content = (
            f"Crop: {row['crop']}\n"
            f"Disease: {row['disease']}\n"
            f"Cause: {row['cause']}\n"
            f"Treatment: {row['treatment']}\n"
            f"Prevention: {row['prevention']}"
        )
        docs.append(Document(page_content=content))
    vectorstore = FAISS.from_documents(docs, embeddings)
    vectorstore.save_local(FAISS_PATH)

# ---------- LOAD LM ----------
tokenizer = AutoTokenizer.from_pretrained(LM_MODEL)
model = AutoModelForCausalLM.from_pretrained(LM_MODEL)
hf_pipeline = pipeline(
    task="text-generation",
    model=model,
    tokenizer=tokenizer,
    max_new_tokens=MAX_TOKENS,
    do_sample=True,
    temperature=0.7,
    repetition_penalty=2.0
)

# ---------- RAG FUNCTION ----------
def generate_rag_response(crop, disease, solution=None):
    """
    Returns only the LM-generated explanation text, without DB placeholders.
    """
    query = f"{crop} {disease}"
    docs = vectorstore.similarity_search(query, k=5)
    
    if not docs:
        return "No relevant information found for this disease."

    # Combine context for LM
    context = "\n\n".join([doc.page_content for doc in docs])

    # Simplified prompt: just ask LM to explain, no strict format
    prompt = f"""
    You are a plant disease assistant. Use the context below to provide a concise explanation
    of the treatment and prevention for the following disease. Only generate natural text.

    Context:
    {context}

    Question: What is the treatment and prevention for {disease} in {crop}?
    Answer:
    """

    output = hf_pipeline(prompt)[0]["generated_text"]

    # Optional: remove the prompt text itself from output
    # GPT2 sometimes repeats the prompt, so we strip it
    if "Question:" in output:
        output = output.split("Question:")[-1].strip()

    return output

