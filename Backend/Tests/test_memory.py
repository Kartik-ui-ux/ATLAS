from pathlib import Path

from Backend.memory.memory_store import MemoryStore
from Backend.memory.memory_retriever import MemoryRetriever

ROOT = Path(__file__).resolve().parents[2]

vault = ROOT / "Memory" / "Obsidian-vault"

store = MemoryStore(
    str(vault)
)

store.store_memory(
    "Projects",
    "Atlas_Project",
    """
    Atlas OS is a multimodal AI assistant.

    It uses:
    - Obsidian
    - ChromaDB
    - NVIDIA NIM
    - ElevenLabs
    """
)

retriever = MemoryRetriever()

results = retriever.search(
    "AI assistant with memory"
)

print(results)