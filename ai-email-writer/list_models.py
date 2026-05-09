from groq import Groq
import os
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv('GROQ_API_KEY')
print(f"API Key found: {api_key is not None}")

if api_key:
    client = Groq(api_key=api_key)
    try:
        models = client.models.list()
        print("Available models:")
        for m in models.data:
            print(f"- {m.id}")
    except Exception as e:
        print(f"Error: {e}")
else:
    print("No API key found")