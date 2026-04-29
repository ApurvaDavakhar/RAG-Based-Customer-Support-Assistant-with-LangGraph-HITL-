from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import HuggingFaceEmbeddings
from transformers import pipeline

# Load embeddings
embedding = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

# Load ChromaDB
vectordb = Chroma(
    persist_directory="chroma_db",
    embedding_function=embedding
)

retriever = vectordb.as_retriever()

# LLM
llm = pipeline(
    "text-generation",
    model="gpt2"
)

def ask_question(query):

    docs = retriever.invoke(query)

    # HITL Escalation
    if len(docs) == 0:
        return "Escalating to human support agent..."

    context = "\n".join([doc.page_content for doc in docs])

    prompt = f"""
You are a customer support assistant.

Answer only from the given context.

Context:
{context}

Question:
{query}

Answer:
"""

    result = llm(
        prompt,
        max_new_tokens=100
    )

    return result[0]['generated_text']