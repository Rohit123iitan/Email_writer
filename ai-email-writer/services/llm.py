import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()


def get_model():
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        raise ValueError("GROQ_API_KEY not found in environment variables")

    # Initialize the Groq client
    client = Groq(api_key=api_key)

    # Pick a Groq model
    model = "llama3-8b-8192"  # or other Groq models like "llama3-70b-8192"

    return client, model


def initialize_llm():
    """Initialize and return LLM instance (alias for get_model)."""
    return get_model()


# Example usage
if __name__ == "__main__":
    client, model = initialize_llm()
    response = client.chat.completions.create(
        model=model,
        messages=[{"role": "user", "content": "Write a short essay on AI in energy systems"}]
    )
    print(response.choices[0].message.content)
