from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv("Secrets/.env")


class NIMClient:

    def __init__(self):

        self.client = OpenAI(
            base_url="https://integrate.api.nvidia.com/v1",
            api_key=os.getenv("NVIDIA_NIM_API_KEY")
        )

    def chat(
        self,
        model,
        messages
    ):

        completion = self.client.chat.completions.create(
            model=model,
            messages=messages,
            temperature=0.7,
            max_tokens=4096
        )

        return completion.choices[0].message.content