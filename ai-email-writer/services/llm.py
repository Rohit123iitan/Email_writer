import os
from dotenv import load_dotenv
from google.genai import Client

load_dotenv()


def get_model():
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise ValueError("GEMINI_API_KEY not found in environment variables")

    # Initialize the new client
    client = Client(api_key=api_key)

    # Pick a valid model from your ListModels output
    model = "models/gemini-2.0-flash-lite-001"   # or "models/gemini-2.5-flash"

    return client, model


def initialize_llm():
    """Initialize and return LLM instance (alias for get_model)."""
    return get_model()


# Example usage
if __name__ == "__main__":
    client, model = initialize_llm()
    response = client.models.generate_content(
        model=model,
        contents=[{"role": "user", "parts": [{"text": "Write a short essay on AI in energy systems"}]}]
    )
    print(response)
