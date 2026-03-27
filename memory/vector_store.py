from langchain.vectorstores import FAISS
from langchain.embeddings import HuggingFaceEmbeddings

embedding = HuggingFaceEmbeddings()

db = FAISS.from_texts(["start"], embedding)

def store_memory(text):
    db.add_texts([text])

def search_memory(query):
    return db.similarity_search(query)