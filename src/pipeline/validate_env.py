import os
from dotenv import load_dotenv

def validate_env():
    load_dotenv()
    if not os.getenv("GROQ_API_KEY"):
        raise EnvironmentError("Missing GROQ_API_KEY in .env")
    print("✅ Environment variables loaded successfully.")
