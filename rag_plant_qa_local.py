# rag_plant_qa_local.py
import os
import pandas as pd
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain.schema import Document
from transformers import pipeline, AutoModelForCausalLM, AutoTokenizer

# ---------- CONFIG ----------
CSV_PATH = "plants.csv"
FAISS_PATH = "plants.faiss"
EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"
LM_MODEL = "gpt2-medium"  # small base model
MAX_TOKENS = 200
TOP_K = 5  # top relevant docs from FAISS

# ---------- LOAD OR BUILD VECTORSTORE ----------
embeddings = HuggingFaceEmbeddings(model_name=EMBEDDING_MODEL)

if os.path.exists(FAISS_PATH):
    print("Loading FAISS vectorstore...")
    vectorstore = FAISS.load_local(
        FAISS_PATH, embeddings, allow_dangerous_deserialization=True
    )
else:
    print("Building FAISS vectorstore from CSV...")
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
    print("FAISS vectorstore saved.")

# ---------- LOAD SMALL CAUSAL LM ----------
print("Loading small causal LM...")
tokenizer = AutoTokenizer.from_pretrained(LM_MODEL)
model = AutoModelForCausalLM.from_pretrained(LM_MODEL, device_map="auto")
hf_pipeline = pipeline(
    task="text-generation",
    model=model,
    tokenizer=tokenizer,
    max_new_tokens=MAX_TOKENS,
    do_sample=True,
    temperature=0.7,
    repetition_penalty=2.0  # prevent repeated text
)

# ---------- RAG QA LOOP ----------
print("🌱 Plant RAG QA (type 'exit' to quit)")
while True:
    query = input("\nEnter your plant description or disease question: ").strip()
    if query.lower() in ["exit", "quit"]:
        break

    try:
        # Retrieve top K relevant documents
        docs = vectorstore.similarity_search(query, k=TOP_K)
        if not docs:
            print("⚠️ No relevant documents found.")
            continue

        # Keep only relevant fields to avoid info overload
        context_lines = []
        for doc in docs:
            lines = doc.page_content.split("\n")
            # include only Disease, Treatment, Prevention
            filtered_lines = [line for line in lines if line.startswith(("Disease", "Treatment", "Prevention"))]
            context_lines.extend(filtered_lines)

        context = "\n".join(context_lines)

        # Build prompt for LM
        prompt = (
            f"You are a plant disease assistant. ONLY use the context below. "
            f"Provide a concise, structured answer with Treatment and Prevention.\n\n"
            f"Context:\n{context}\n\n"
            f"Question: {query}\nAnswer (format exactly like 'Treatment: ... ; Prevention: ...'):"
        )


        # Generate answer
        answer = hf_pipeline(prompt)[0]["generated_text"]

        # Clean output to remove repeated prompt text if GPT2 echoes it
        if answer.startswith(prompt):
            answer = answer[len(prompt):].strip()

        print("\n✅ Answer:\n", answer)

    except Exception as e:
        print(f"⚠️ Retrieval/Error: {e}")
