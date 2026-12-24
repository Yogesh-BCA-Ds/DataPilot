# from app.providers.factory import get_provider
# from app.providers.base import AIProvider

# provider = get_provider()

# print("Provider initialized:", isinstance(provider, AIProvider))
# print("Provider class:", type(provider).__name__)

from unittest.mock import patch
from app.agent.assistant import ask_ai

with patch.object(
    assistant.provider,
    "generate",
    return_value="Mock AI response"
):
    response = assistant.ask_ai("Test prompt")
    print(response)