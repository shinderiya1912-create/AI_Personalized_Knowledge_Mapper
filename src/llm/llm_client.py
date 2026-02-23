import os
from langchain_groq import ChatGroq


class LLMClient:
    """
    Centralized LLM handler.
    Ensures long, complete responses.
    """

    def __init__(self):
        self.model = ChatGroq(
            api_key=os.getenv("GROQ_API_KEY"),
            model_name="llama3-70b-8192",   # Large context
            temperature=0.3,
            max_tokens=4096                # Prevent truncation
        )

    def generate(self, prompt: str) -> str:
        response = self.model.invoke(prompt)
        return response.content.strip()