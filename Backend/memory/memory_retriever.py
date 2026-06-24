from Backend.memory.embeddings import AtlasEmbeddingModel
from Backend.memory.chroma_manager import ChromaManager


class MemoryRetriever:

    def __init__(self):

        self.embedder = AtlasEmbeddingModel()
        self.chroma = ChromaManager()

    def search(
        self,
        query: str,
        n_results: int = 5
    ):

        embedding = self.embedder.embed_text(
            query
        )

        return self.chroma.search(
            embedding,
            n_results
        )