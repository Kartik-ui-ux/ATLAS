from Backend.models.nim_client import NIMClient
from Backend.models.model_router import ModelRouter
from Backend.memory.memory_retriever import MemoryRetriever


class CEOAgent:

    def __init__(self):

        self.nim = NIMClient()
        self.router = ModelRouter()
        self.memory = MemoryRetriever()

    def think(self, user_input):

        memories = self.memory.search(
            user_input,
            n_results=5
        )

        memory_context = ""

        if memories and memories["documents"]:

            docs = memories["documents"][0]

            memory_context = "\n".join(docs)

        model = self.router.select_model(
            "chat"
        )

        response = self.nim.chat(
            model=model,
            messages=[
                {
                    "role": "system",
                    "content": f"""
You are Atlas.

Use the following memories when relevant:

{memory_context}
"""
                },
                {
                    "role": "user",
                    "content": user_input
                }
            ]
        )

        return response