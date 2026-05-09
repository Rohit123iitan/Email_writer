import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

def get_model():
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        raise ValueError("GROQ_API_KEY not found in environment variables")

    client = Groq(api_key=api_key)
    model = "llama-3.1-8b-instant"   
    return client, model

def initialize_llm():
    return get_model()

