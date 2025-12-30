from pathlib import Path
from app.rag.vectorstore import build_vectorstore

VECTOR_STORE = None

def get_relevant_docs(query: str):
    global VECTOR_STORE

    if VECTOR_STORE is None:
        text = Path("data/docs.txt").read_text(encoding="utf-8")
        VECTOR_STORE = build_vectorstore(text)

    docs = VECTOR_STORE.similarity_search(query, k=3)
    return "\n".join(d.page_content for d in docs)
