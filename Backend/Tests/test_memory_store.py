from pathlib import Path

from Backend.memory.memory_store import MemoryStore

ROOT = Path(__file__).resolve().parents[2]

vault = ROOT / "Memory" / "Obsidian-vault"

memory = MemoryStore(
    str(vault)
)

memory.store_memory(
    folder="Projects",
    title="Atlas",
    content="""
Atlas OS is a multimodal AI assistant.

Models:
- DeepSeek V4 Flash
- DeepSeek V4 Pro
- Qwen 3.5

Voice:
- Whisper
- ElevenLabs

Memory:
- Obsidian
- ChromaDB

UI:
- PySide6
"""
)

print("Memory Stored")