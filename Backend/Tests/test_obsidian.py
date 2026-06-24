from pathlib import Path
from Backend.memory.obsidian_manager import ObsidianManager

ROOT = Path(__file__).resolve().parents[2]

vault = ROOT / "Memory" / "Obsidian-vault"

obsidian = ObsidianManager(str(vault))

obsidian.create_note(
    "Projects",
    "Atlas",
    "# Atlas OS\n\nFirst memory."
)

print(
    obsidian.read_note(
        "Projects",
        "Atlas"
    )
)