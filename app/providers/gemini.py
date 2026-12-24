import os
from dotenv import load_dotenv
from google import genai
from google.genai.errors import APIError

from app.providers.base import AIProvider, ProviderError

load_dotenv()


class GeminiProvider(AIProvider):

    def __init__(self):
        api_key = os.getenv("GEMINI_API_KEY")

        if not api_key:
            raise ValueError("GEMINI_API_KEY not found.")

        self.client = genai.Client(api_key=api_key)

    def generate(self, prompt: str) -> str:

        try:
            interaction = self.client.interactions.create(
                model="gemini-3.5-flash-lite",
                input=prompt
            )

            return interaction.output_text

        except APIError as e:
            raise ProviderError(f"Gemini API error: {e}") from e