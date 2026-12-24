from app.providers.factory import get_provider
from app.providers.base import ProviderError

provider = get_provider()


def ask_ai(prompt: str) -> str:
    try:
        return provider.generate(prompt)

    except ProviderError as e:
        return f"AI Provider Error: {e}"