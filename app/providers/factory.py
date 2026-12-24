import os
from dotenv import load_dotenv

from app.providers.gemini import GeminiProvider

load_dotenv()


def get_provider():

    provider_name = os.getenv("AI_PROVIDER", "gemini").lower()

    if provider_name == "gemini":
        return GeminiProvider()

    else:
        raise ValueError(
            f"Unsupported AI provider: {provider_name}"
        )