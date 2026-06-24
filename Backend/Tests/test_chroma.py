from Backend.memory.embeddings import AtlasEmbeddingModel
from Backend.memory.chroma_manager import ChromaManager

embedder = AtlasEmbeddingModel()
chroma = ChromaManager()

text = """
Atlas OS is a multimodal AI companion
with long term memory.
"""

embedding = embedder.embed_text(text)

chroma.add_memory(
    "memory_001",
    text,
    embedding
)

results = chroma.search(
    embedder.embed_text(
        "AI assistant memory"
    )
)

print(results)