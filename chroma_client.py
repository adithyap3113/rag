import chromadb
from embeddings import embedding_fn

PERSIST_DIR = "chroma_store"

client = chromadb.PersistentClient(path=PERSIST_DIR)


def get_general_collection():
    return client.get_or_create_collection(
        name="general_collection",
        embedding_function=embedding_fn,
        metadata={"hnsw:space": "cosine"}
    )