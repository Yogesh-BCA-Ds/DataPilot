import os
from dotenv import load_dotenv
from google import genai
from google.genai.errors import APIError

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY not found. Check your .env file.")

client = genai.Client(api_key=api_key)

def ask_ai(prompt):
    if not prompt or not prompt.strip():
        return "Please provide a valid prompt."
    try:
        interaction = client.interactions.create(
            model="gemini-3.5-flash-lite",
            input=prompt
        )

        return interaction.output_text

    except APIError as e:
        print(f"Gemini API error: {e}")

    except Exception as e:
        print(f"Unexpected error: {e}")