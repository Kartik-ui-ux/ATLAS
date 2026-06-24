class ModelRouter:

    def __init__(self):

        self.routes = {

            "chat":
            "deepseek-ai/deepseek-v4-flash",

            "coding":
            "deepseek-ai/deepseek-v4-pro",

            "planning":
            "deepseek-ai/deepseek-v4-pro",

            "memory":
            "qwen/qwen3.5-122b-a10b",

            "research":
            "qwen/qwen3.5-397b-a17b",

            "vision":
            "google/paligemma",

            "image":
            "google/diffusiongemma-26b-a4b-it"
        }

    def select_model(self, task_type):

        return self.routes.get(
            task_type,
            "deepseek-ai/deepseek-v4-flash"
        )