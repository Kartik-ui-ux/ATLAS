import uuid

from Backend.memory.obsidian_manager import ObsidianManager
from Backend.memory.embeddings import AtlasEmbeddingModel
from Backend.memory.chroma_manager import ChromaManager


class MemoryStore:

    def __init__(self, vault_path):

        self.obsidian = ObsidianManager(vault_path)
        self.embedder = AtlasEmbeddingModel()
        self.chroma = ChromaManager()

    def store_memory(
        self,
        folder: str,
        title: str,
        content: str
    ):

        self.obsidian.create_note(
            folder,
            title,
            content
        )

        embedding = self.embedder.embed_text(
            content
        )

        memory_id = str(uuid.uuid4())

        self.chroma.add_memory(
            memory_id,
            content,
            embedding
        )

        return memory_id