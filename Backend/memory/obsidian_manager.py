from pathlib import Path
from datetime import datetime

class ObsidianManager:
    def __init__(self, vault_path: str):
        self.vault = Path(vault_path)

        if not self.vault.exists():
            raise FileNotFoundError(
                f"Vault not found: {vault_path}"
            )

    def create_note(
        self,
        folder: str,
        title: str,
        content: str
    ):
        note_folder = self.vault / folder
        note_folder.mkdir(parents=True, exist_ok=True)

        note_path = note_folder / f"{title}.md"

        with open(note_path, "w", encoding="utf-8") as f:
            f.write(content)

        return str(note_path)

    def read_note(
        self,
        folder: str,
        title: str
    ):
        note_path = self.vault / folder / f"{title}.md"

        if not note_path.exists():
            return None

        return note_path.read_text(
            encoding="utf-8"
        )

    def append_note(
        self,
        folder: str,
        title: str,
        content: str
    ):
        note_path = self.vault / folder / f"{title}.md"

        with open(note_path, "a", encoding="utf-8") as f:
            f.write(
                f"\n\n{datetime.now()}\n{content}"
            )

        return True

    def list_notes(self, folder: str):
        note_folder = self.vault / folder

        if not note_folder.exists():
            return []

        return [
            f.name
            for f in note_folder.glob("*.md")
        ]