import chromadb
from pathlib import Path

class ChromaManager:

    def __init__(self):

        db_path = (
            Path(__file__)
            .resolve()
            .parents[2]
            / "Memory"
            / "ChromaDB"
        )

        self.client = chromadb.PersistentClient(
            path=str(db_path)
        )

        self.collection = self.client.get_or_create_collection(
            name="atlas_memory"
        )

    def add_memory(
        self,
        memory_id,
        content,
        embedding
    ):
        self.collection.upsert(
            ids=[memory_id],
            documents=[content],
            embeddings=[embedding]
        )

    def search(
        self,
        embedding,
        n_results=5
    ):
        return self.collection.query(
            query_embeddings=[embedding],
            n_results=n_results
        )